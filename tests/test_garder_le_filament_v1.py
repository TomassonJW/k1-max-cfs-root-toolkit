"""garder-le-filament-v1 (ADR-089, document 121): keep the filament, soak the bed.

Pinned here, without any printer transport:

- every test of the owned end in service (cfs-unstable-slot-v9, and through it
  v8 down to v5) is rerun on the new end module;
- every test of the Garder le Z mode is rerun on the new kctrl_z_keep;
- the owned end with the Garder le filament switch: a normal end keeps the
  filament uncut, nothing else changes;
- the switch itself (kctrl_filament_keep);
- the bed of a start from a kept Z: it heats during the material step and the
  prime line waits until it has held its target for 25 s;
- START_PRINT rendered with Jinja, from the very bytes the installer writes.
"""

import importlib.util
import inspect
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

import test_garder_le_z_v1 as zt

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/k1-control-v1/garder-le-filament-v1'
MACRO = 'k1-control-owned-start-print-v2.cfg'


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


END = load('end_garder_le_filament', PACKAGE / 'kctrl_end.py')
KEEP = load('z_keep_garder_le_filament', PACKAGE / 'kctrl_z_keep.py')
FILAMENT = load('filament_keep_garder_le_filament', PACKAGE / 'kctrl_filament_keep.py')
deploy = load('garder_le_filament_deploy', PACKAGE / 'deploy.py')

# -- the owned end in service, rerun on the new module ------------------------
v9 = load('v9_replay_for_filament', Path(__file__).with_name('test_cfs_unstable_slot_v9.py'))
v9.END = v9.v8.END = v9.v7.END = v9.v7.v6.END = END
v5 = v9.v5
END_RERUN = {'end_' + name: value for name, value in vars(v9).items() if name.startswith('test_')}
assert len(END_RERUN) > 100
globals().update({'test_' + name: value for name, value in END_RERUN.items()})
successor, v6_fixture = v9.successor, v9.v6_fixture

# -- the Garder le Z mode, rerun on the new module ----------------------------
Z_RERUN = {name: value for name, value in vars(zt).items()
           if name.startswith('test_') and 'Printer()' in inspect.getsource(value)}
assert len(Z_RERUN) >= 30
globals().update({'test_z_' + name[5:]: value for name, value in Z_RERUN.items()})


@pytest.fixture(autouse=True)
def new_modules(monkeypatch):
    monkeypatch.setattr(zt, 'keep_module', KEEP)
    monkeypatch.setattr(zt.Printer, 'getfloat', lambda self, key, default, **bounds: default,
                        raising=False)
    monkeypatch.setattr(zt, 'deploy', deploy)


# ---------------------------------------------------------------------------
# The owned end with Garder le filament
# ---------------------------------------------------------------------------

class Choice:
    """kctrl_filament_keep as the end sees it."""

    def __init__(self, wanted=True, error=None):
        self.answer, self.error, self.told = wanted, error, []

    def wanted(self):
        if self.error:
            raise self.error
        return self.answer

    def kept(self, route, filename):
        self.told.append((route, filename))


def ended(choice, head=True):
    p, c = v9.job(0xE)
    p.obj['kctrl_filament_keep'] = choice
    p.obj['filament_switch_sensor filament_sensor_2'].status['filament_detected'] = head
    if not head:
        p.obj['box'].status['T1'] = {'state': 'connect', 'filament': 'None'}
    v5.base.finish(p, c)
    return p, c


def test_a_normal_end_with_the_switch_on_keeps_the_filament_uncut():
    choice = Choice()
    p, c = ended(choice)
    s = p.gcode.scripts
    assert c.phase == 'complete' and not c.failure and not p.shutdowns
    assert 'BOX_CUT_MATERIAL' not in s and v5.REWIND not in s and 'G1 E-20 F5000' not in s
    assert 'END_PRINT_NO_M84' not in s
    # The refill comes back on last, as after every end.
    assert s[-len(END.RETAINED_FINISH) - 2:] == [*END.RETAINED_FINISH, 'M84',
                                                'BOX_ENABLE_AUTO_REFILL ENABLE=1']
    assert s.index('BOX_ENABLE_AUTO_REFILL ENABLE=0') < s.index('Qmode_exit')
    status = c.get_status()
    assert status['retained'] is True and status['kept_by_choice'] is True
    assert status['slot'] == 'T1B'
    assert choice.told == [('T1B', 'synthetic.gcode')]
    assert 'Garder le filament' in p.gcode.messages[-1]
    assert p.obj['extruder'].status['target'] == 0 and p.obj['heater_bed'].status['target'] == 0
    # Switched off before anything, back on at the end: same as every end.
    assert status['auto_refill_restore_pending'] is False
    assert p.obj['box'].status['auto_refill'] == 1
    assert p.obj['toolhead'].moves == []


@pytest.mark.parametrize('choice', [None, Choice(False), Choice(error=RuntimeError('x'))])
def test_switch_off_absent_or_unreadable_ends_as_before(choice):
    p, c = ended(choice)
    assert c.phase == 'complete' and p.gcode.scripts.count(v5.REWIND) == 1
    assert 'BOX_CUT_MATERIAL' in p.gcode.scripts
    assert c.get_status()['kept_by_choice'] is False and c.get_status()['retained'] is False
    if choice is not None and not choice.error:
        assert choice.told == []


def test_an_empty_head_has_nothing_to_keep():
    choice = Choice()
    p, c = ended(choice, head=False)
    assert c.phase == 'complete' and 'END_PRINT_NO_M84' in p.gcode.scripts
    assert choice.told == [] and c.get_status()['kept_by_choice'] is False


def test_a_cancellation_through_the_owned_end_is_not_a_choice():
    choice = Choice()
    p, c = v9.job(0xE)
    p.obj['kctrl_filament_keep'] = choice
    c._request(v5.base.Cmd(), 'annulation')
    p.sd.active = False
    p.sd.do_resume_status = False
    p.reactor.drain()
    assert c.reason == 'annulation' and choice.told == []
    assert c.get_status()['kept_by_choice'] is False


def test_a_route_that_cannot_be_resolved_still_fails_as_before():
    choice = Choice()
    p, c = v9.job(0xE)
    p.obj['kctrl_filament_keep'] = choice
    p.obj['box'].status['T1'] = {'state': 'connect', 'filament': 'None'}
    v5.base.finish(p, c)
    assert c.phase == 'failed' and choice.told == []
    assert p.obj['extruder'].status['target'] == 0


# ---------------------------------------------------------------------------
# The switch
# ---------------------------------------------------------------------------

class Klipper:
    def __init__(self):
        self.objects, self.mux, self.commands, self.said = {}, {}, {}, []
        self.objects['display_status'] = SimpleNamespace(message=None)
        self.objects['gcode'] = self
        self.keep = FILAMENT.load_config(self)

    def get_printer(self): return self
    def get_reactor(self): return self
    def lookup_object(self, name): return self.objects[name]
    def add_object(self, name, obj): self.objects[name] = obj
    def register_mux_command(self, cmd, key, value, func, desc=None):
        self.mux[(cmd, key, value)] = func
    def register_command(self, name, func, desc=None): self.commands[name] = func

    def gcmd(self, **params):
        printer = self

        class Command(zt.Gcmd):
            def get_int(self, key, default=None, **bounds):
                return int(self.params[key]) if key in self.params else default
            def get_float(self, key, default=None, **bounds):
                return float(self.params[key]) if key in self.params else default
            def respond_info(self, text):
                printer.said.append(text)
        return Command(**params)

    def switch(self, value):
        self.mux[('SET_PIN', 'PIN', 'garder_le_filament')](self.gcmd(VALUE='%.2f' % value))


def test_the_switch_is_off_at_start_and_drawn_in_mainsail():
    k = Klipper()
    status = k.keep.get_status()
    assert status['state'] == 'off' and status['value'] == 0. and status['installed'] is True
    assert k.objects['output_pin garder_le_filament'] is k.keep
    assert not k.keep.wanted()


def test_the_switch_on_and_off():
    k = Klipper()
    k.switch(1)
    assert k.keep.wanted() and k.keep.get_status()['value'] == 1.
    assert 'reste en tete' in k.objects['display_status'].message
    k.keep.kept('T1B', 'cube.gcode')
    assert k.keep.get_status()['last'] == {'slot': 'T1B', 'file': 'cube.gcode'}
    assert 'purge sans recharger' in k.objects['display_status'].message
    assert k.keep.wanted()                      # stays on for the next parts
    k.switch(0)
    assert not k.keep.wanted() and k.objects['display_status'].message is None


def test_the_console_command_and_plain_messages():
    k = Klipper()
    k.commands['KCTRL_FILAMENT_KEEP'](k.gcmd(ENABLE='1'))
    k.commands['KCTRL_FILAMENT_KEEP'](k.gcmd())
    k.keep.kept('T2A', 'b.gcode')
    k.commands['KCTRL_FILAMENT_KEEP'](k.gcmd(ENABLE='0'))
    assert k.keep.get_status()['state'] == 'off'
    for text in k.said + [k.keep.message or '']:
        assert text.isascii() and "'" not in text and not text.startswith('!!'), text


# ---------------------------------------------------------------------------
# The bed of a start from a kept Z
# ---------------------------------------------------------------------------

class Bed(zt.Printer):
    """A start from a kept Z: the bed climbs 1 C a second from 30 C."""

    def __init__(self, target=60., rate=1., start=30.):
        super().__init__()
        self.data['print_stats']['state'] = 'printing'
        self.data['heater_bed'] = {'target': target, 'temperature': start}
        self.objects['heater_bed'] = zt.Status(self.data['heater_bed'])
        self.rate, self.start, self.began = rate, start, self.now
        self.shutdown = False
        self.cancel_at = self.retarget_at = None
        self.heaters_off = 0

    def is_shutdown(self): return self.shutdown

    def climb(self):
        bed = self.data['heater_bed']
        bed['temperature'] = min(bed['target'], self.start + self.rate * (self.now - self.began))

    def pause(self, when):
        while self.now < when:
            self.now = min(when, self.now + .25)
            self.climb()
            if self.cancel_at is not None and self.now >= self.cancel_at:
                self.cancel_at = None
                self.fire('gcode:cancel')
            if self.retarget_at is not None and self.now >= self.retarget_at:
                self.retarget_at = None
                self.data['heater_bed']['target'] = 0.
            if self.timer[1] <= self.now:
                self.timer[1] = self.timer[0](self.now)
        return self.now

    def soak(self, **params):
        return self.run('KCTRL_BED_SOAK', TARGET='60', **params)


def test_the_bed_heats_during_the_material_step_and_is_counted_from_its_target():
    b = Bed()
    b.run('KCTRL_BED_SOAK_ARM', TARGET='60')
    b.pause(b.now + 100.)                  # load and purge: 30 C at 1 C/s, 60 C at +29 s
    before = b.now
    b.soak()
    assert b.now == before                 # 70 s at 60 C already: no wait
    assert b.said[-1].startswith('K1 Control: plateau a 60 C depuis 7')
    assert b.keep.get_status()['soaking'] is None and b.keep.get_status()['soak_count'] == 1


def test_a_quick_material_step_waits_25_s_after_the_target():
    b = Bed()
    b.run('KCTRL_BED_SOAK_ARM', TARGET='60')
    b.pause(b.now + 10.)
    b.soak()
    reached = b.began + 29.
    assert reached + 25. <= b.now <= reached + 25. + 1.5
    assert 'premiere couche 25 s apres' in b.said[0]


def test_without_its_arm_the_wait_counts_from_its_own_reading():
    b = Bed(start=60.)
    begun = b.now
    b.soak()
    assert begun + 25. <= b.now <= begun + 26.5


def test_a_bed_that_drops_starts_the_count_again():
    b = Bed()
    b.run('KCTRL_BED_SOAK_ARM', TARGET='60')
    b.pause(b.now + 40.)                    # reached at +29 s
    b.start, b.began = 50., b.now           # door open: 50 C, back at 60 C 10 s later
    b.climb()
    b.tick()
    b.soak()
    assert b.now >= b.began + 9. + 25.          # 59 C counts as reached, as M190


@pytest.mark.parametrize('stop, reason', [
    ('cancel', 'annulee'), ('retarget', 'consigne du plateau changee'),
    ('stopped', 'impression arretee'), ('shutdown', 'Klipper arrete'),
    ('timeout', 'plateau pas a 60 C')])
def test_a_wait_that_cannot_finish_stops_the_start_with_heaters_off(stop, reason):
    b = Bed(rate=0. if stop == 'timeout' else 1.)
    b.run('KCTRL_BED_SOAK_ARM', TARGET='60')
    if stop == 'cancel':
        b.cancel_at = b.now + 5.
    elif stop == 'retarget':
        b.retarget_at = b.now + 5.
    elif stop == 'stopped':
        b.data['print_stats']['state'] = 'error'
    elif stop == 'shutdown':
        b.shutdown = True
    with pytest.raises(RuntimeError, match=reason) as error:
        b.soak()
    assert 'chauffes coupees' in str(error.value) and b.heaters_off == 1
    assert b.keep.get_status()['soaking'] is None


def test_the_watch_forgets_a_soak_whose_print_stopped():
    b = Bed()
    b.run('KCTRL_BED_SOAK_ARM', TARGET='60')
    b.data['print_stats']['state'] = 'error'
    b.tick()
    assert b.keep.get_status()['soaking'] is None and b.timer[1] == b.NEVER


def test_soak_messages_are_plain():
    b = Bed()
    b.run('KCTRL_BED_SOAK_ARM', TARGET='60')
    b.soak()
    for text in b.said:
        assert text.isascii() and "'" not in text and not text.startswith('!!'), text


# ---------------------------------------------------------------------------
# START_PRINT, rendered from the bytes the installer writes
# ---------------------------------------------------------------------------

def test_a_start_that_presses_the_plate_waits_for_the_bed_before_the_contact():
    lines = zt.render({'state': 'waiting', 'kept': None})
    assert 'KCTRL_BED_SOAK_ARM TARGET=55.0' not in lines and 'KCTRL_BED_SOAK TARGET=55.0' not in lines
    order = [lines.index(line) for line in (
        'M140 S55.0', 'M190 S55.0', 'G4 P20000', 'ACCURATE_G28', 'KCTRL_START_MATERIAL',
        '_KCTRL_PRIME_LINE')]
    assert order == sorted(order)


def test_a_start_on_a_kept_z_heats_the_bed_during_the_material_step():
    lines = zt.render(zt.armed_status())
    assert 'M190 S55.0' not in lines and 'G4 P20000' not in lines
    order = [lines.index(line) for line in (
        'KCTRL_Z_KEEP_BEGIN PATH=kept', 'M140 S55.0', 'KCTRL_BED_SOAK_ARM TARGET=55.0',
        'KCTRL_Z_KEEP_USE', 'KCTRL_START_REFERENCE_READY', 'KCTRL_START_MATERIAL',
        'M109 S200.0', 'KCTRL_BED_SOAK TARGET=55.0', '_KCTRL_PRIME_LINE')]
    assert order == sorted(order)
    assert lines.count('KCTRL_BED_SOAK TARGET=55.0') == 1


def test_the_edits_are_the_only_change_and_the_section_is_declared():
    before = deploy.old_bytes(MACRO).decode().splitlines()
    after = deploy.new_bytes(MACRO).decode().splitlines()
    assert [line for line in before if line not in after] == []
    assert after.count('[kctrl_filament_keep]') == 1
    assert after.index('[kctrl_z_keep]') < after.index('[kctrl_filament_keep]') < after.index('[kctrl_start]')


def test_manifest_is_current_and_builds_on_what_is_in_service():
    saved = json.loads((PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
    assert saved == deploy.manifest()
    files = {entry['name']: entry for entry in saved['files']}
    assert files['kctrl_filament_keep.py']['before_sha256'] is None
    z = {entry['name']: entry for entry in json.loads(
        (ROOT / 'packages/k1-control-v1/garder-le-z-v1/manifest.json').read_text())['files']}
    for name in ('kctrl_z_keep.py', MACRO):
        assert files[name]['before_sha256'] == z[name]['sha256']
    assert saved['protected'][deploy.EXTRAS + 'kctrl_start.py'] == z['kctrl_start.py']['sha256']


def test_the_three_modules_parse_for_klipper_s_python():
    import ast
    for name in ('kctrl_end.py', 'kctrl_z_keep.py', 'kctrl_filament_keep.py'):
        ast.parse((PACKAGE / name).read_text(encoding='utf-8'), feature_version=(3, 8))
    for module in (END, KEEP, FILAMENT):
        assert 'garder-le-filament-v1' in inspect.getsource(module)
    assert "'revision': 'garder-le-filament-v1'" in inspect.getsource(END.KctrlEnd.get_status)
