"""sans-purge-v1 (ADR-090, document 122): start again without purging.

Pinned here, without any printer transport:

- every start test of garder-le-z-v1, and through it of every earlier start,
  is rerun on the new start module, and every Garder le Z and bed soak test on
  the new kctrl_z_keep;
- the chain of switches: Garder le Z, then Garder le filament, then Sans purge,
  none without the one before, all off with the first;
- the ticket a normal end leaves, good for one start;
- the start itself: nothing pushed but what the end pulled, the same way
  through the bin, and the usual purge at the first doubt.
"""

import ast
import importlib
import importlib.util
import inspect
import json
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace

import pytest

import test_garder_le_filament_v1 as ft
import test_garder_le_z_v1 as zt
import test_retained_start_integration as base
from test_retained_start_integration import Gcmd

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/k1-control-v1/sans-purge-v1'
NAME = '_sans_purge'
package = ModuleType(NAME)
package.__path__ = [str(PACKAGE)] + zt.package.__path__
sys.modules[NAME] = package
module = importlib.import_module(NAME + '.kctrl_start')
policy = importlib.import_module(NAME + '.kctrl_start_policy')
KEEP = importlib.import_module(NAME + '.kctrl_z_keep')
FILAMENT = importlib.import_module(NAME + '.kctrl_filament_keep')
spec = importlib.util.spec_from_file_location('sans_purge_deploy', PACKAGE / 'deploy.py')
deploy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deploy)

PUSH = 'G1 E20 F360.00000'
SOAK = 'KCTRL_BED_SOAK TARGET=55 KEEP=1'

ADAPTED = ('test_rerun_revision_and_grammar', 'test_manifest_is_current_and_names_the_new_file',
           'test_the_edits_are_the_only_change_and_the_section_is_declared',
           # START_PRINT has its own newer tests in test_garder_le_filament_v1.
           'test_a_start_on_a_kept_z_never_presses_the_plate')
RERUN = {name: value for name, value in vars(zt).items()
         if name.startswith('test_') and name not in ADAPTED}
BED = {'test_bed_' + name[5:]: value for name, value in vars(ft).items()
       if name.startswith('test_') and 'Bed(' in inspect.getsource(value)}
assert len(RERUN) >= 200 and len(BED) >= 7
globals().update(RERUN)
globals().update(BED)
pytest_generate_tests = zt.pytest_generate_tests


@pytest.fixture(autouse=True)
def new_module(monkeypatch, request):
    adopt(monkeypatch, request)


def adopt(monkeypatch, request):
    monkeypatch.setattr(zt, 'module', module)
    monkeypatch.setattr(zt, 'keep_module', KEEP)
    monkeypatch.setattr(zt.Printer, 'getfloat', lambda self, key, default, **bounds: default,
                        raising=False)
    monkeypatch.setattr(zt, 'deploy', ft.deploy)         # START_PRINT is not touched
    monkeypatch.setattr(zt.relay, 'module', module)
    monkeypatch.setattr(zt.front, 'module', module)
    monkeypatch.setattr(zt.front, 'policy', policy)
    monkeypatch.setattr(zt.front, 'PACKAGE', zt.relay.PACKAGE)
    monkeypatch.setattr(zt.front, 'Guard', zt.relay.guard.KctrlPurgeGuard)
    zt.front.adopt(monkeypatch, request)


def test_rerun_revision_and_grammar(tmp_path):
    assert base.module is module
    m = zt.relay.printing(tmp_path)
    assert m.owner.get_status()['revision'] == 'sans-purge-v1'
    assert m.owner.get_status()['no_purge'] is False
    for name in deploy.BEFORE:
        source = (PACKAGE / name).read_text(encoding='utf-8')
        ast.parse(source, feature_version=(3, 8))
        assert "REVISION = 'sans-purge-v1'" in source


# ---------------------------------------------------------------------------
# The chain of switches
# ---------------------------------------------------------------------------

class Panel(zt.Printer):
    """Klipper with both modules and the three Mainsail switches."""

    def __init__(self):
        super().__init__()
        self.e = 1000.
        self.objects['toolhead'].get_position = lambda: [150., 150., 80., self.e]
        self.filament = FILAMENT.load_config(self)
        self.objects['kctrl_filament_keep'] = self.filament
        self.objects['kctrl_z_keep'] = self.keep

    def pin(self, name, value):
        self.mux[('SET_PIN', 'PIN', name)](self.gcmd(VALUE='%.2f' % value))

    def all_on(self):
        for name in ('garder_le_z', 'garder_le_filament', 'sans_purge'):
            self.pin(name, 1)
        assert self.filament.wanted() and self.filament.no_purge is True
        return self

    def shown(self):
        return tuple(self.objects['output_pin ' + name].get_status(self.now)['value']
                     for name in ('garder_le_z', 'garder_le_filament', 'sans_purge'))

    def kept_end(self, pulled=3., slot='T1B'):
        """kctrl_end keeping the filament: asks, parks, M84, reports."""
        self.print_job()
        self.data['kctrl_end'].update(phase='finalizing', reason='fin', pending=True)
        assert self.filament.wanted()
        self.e -= pulled
        self.run('M84')
        self.data['kctrl_end'].update(phase='complete', pending=False)
        self.data['print_stats']['state'] = 'complete'
        self.filament.kept(slot, 'cube.gcode')
        self.tick()
        return self


def test_all_off_at_start_and_drawn_in_mainsail():
    p = Panel()
    assert p.shown() == (0., 0., 0.) and not p.filament.wanted()
    assert {'output_pin garder_le_filament', 'output_pin sans_purge'} <= set(p.objects)


def test_keeping_the_filament_needs_garder_le_z():
    p = Panel()
    p.pin('garder_le_filament', 1)
    assert not p.filament.wanted() and 'Garder le Z' in p.display()
    # On for an instant so that the screen redraws its switch, then off.
    assert p.shown() == (0., 1., 0.)
    p.now += 1.5
    assert p.shown() == (0., 0., 0.)


def test_no_purge_needs_the_filament_kept():
    p = Panel()
    p.pin('sans_purge', 1)
    assert p.filament.no_purge is False and 'Garder le Z, puis' in p.display()
    p.pin('garder_le_z', 1)
    p.pin('sans_purge', 1)
    assert p.filament.no_purge is False and 'Garder le filament' in p.display()
    p.now += 1.5
    assert p.shown() == (1., 0., 0.)


def test_each_switch_takes_the_next_ones_down():
    p = Panel().all_on()
    p.pin('sans_purge', 0)
    assert p.shown() == (1., 1., 0.)
    p.pin('sans_purge', 1)
    p.pin('garder_le_filament', 0)
    assert p.shown() == (1., 0., 0.)
    p = Panel().all_on()
    p.pin('garder_le_z', 0)
    assert p.shown() == (0., 0., 0.)


@pytest.mark.parametrize('loss', ['cancel', 'm84', 'homed', 'shutdown'])
def test_every_loss_of_the_z_turns_the_three_off(loss):
    p = Panel().all_on().kept_end()
    assert p.filament.ticket
    if loss == 'cancel':
        p.fire('gcode:cancel')
    elif loss == 'm84':
        p.run('M84')
    elif loss == 'homed':
        p.fire('homing:home_rails_end', None, [SimpleNamespace(get_name=lambda: 'stepper_z')])
    else:
        p.fire('klippy:shutdown')
    assert p.shown() == (0., 0., 0.) and p.filament.ticket is None


def test_a_z_lost_inside_the_end_is_not_switched_back_on():
    p = Panel().all_on()
    p.data['gcode_macro xyz_ready']['z_ready'] = 0
    p.kept_end()
    assert p.shown() == (0., 0., 0.) and p.filament.ticket is None
    assert p.filament.kept_count == 1 and 'nettoyer la buse' in p.display()


def test_the_console_commands_and_plain_messages():
    p = Panel()
    for name in ('KCTRL_FILAMENT_KEEP', 'KCTRL_NO_PURGE'):
        p.run(name, ENABLE='1')
        p.run(name)
    p.all_on()
    p.run('KCTRL_NO_PURGE', ENABLE='1')
    p.kept_end()
    assert 'sans purge' in p.display()
    p.said.append(p.display())
    p.run('KCTRL_NO_PURGE', ENABLE='0')
    p.run('KCTRL_NO_PURGE', ENABLE='0')
    p.run('KCTRL_FILAMENT_KEEP', ENABLE='0')
    for text in p.said:
        assert text.isascii() and "'" not in text and not text.startswith('!!'), text


# ---------------------------------------------------------------------------
# The ticket
# ---------------------------------------------------------------------------

def test_a_kept_end_leaves_a_ticket_for_one_start():
    p = Panel().all_on().kept_end()
    ticket, why = p.filament.take_ticket('T1B', p.e)
    assert why == '' and ticket['pulled'] == pytest.approx(3.) and ticket['slot'] == 'T1B'
    assert p.filament.take_ticket('T1B', p.e) == (None, 'pas de fin gardee juste avant')


@pytest.mark.parametrize('slot, jog, why', [
    ('T1A', 0., 'autre bobine'), ('T1B', 5., 'extrudeur a bouge'), ('T1B', -5., 'extrudeur a bouge')])
def test_a_ticket_that_does_not_fit_purges(slot, jog, why):
    p = Panel().all_on().kept_end()
    ticket, reason = p.filament.take_ticket(slot, p.e + jog)
    assert ticket is None and why in reason and p.filament.ticket is None


@pytest.mark.parametrize('pulled', [30., -2.])
def test_an_end_that_moved_the_filament_oddly_leaves_no_ticket(pulled):
    p = Panel().all_on().kept_end(pulled=pulled)
    assert p.filament.ticket is None and 'par une purge' in p.display()


def test_switch_off_takes_the_ticket_silently():
    p = Panel().all_on().kept_end()
    p.pin('sans_purge', 0)
    assert p.filament.take_ticket('T1B', p.e) == (None, '')
    assert p.filament.ticket is None


# ---------------------------------------------------------------------------
# The start
# ---------------------------------------------------------------------------

class Keep:
    def __init__(self, machine, ticket=True, why=''):
        self.m, self.why, self.asked, self.skipped = machine, why, [], []
        self.ticket = ({'slot': 'T1B', 'file': 'cube.gcode', 'extruder': 0., 'pulled': 3.}
                       if ticket else None)

    def take_ticket(self, slot, extruder):
        self.asked.append((slot, extruder))
        return self.ticket, self.why

    def purge_skipped(self, slot): self.skipped.append(slot)


def kept_start(tmp_path, keep=True, adopt=True, **machine):
    m = base.Machine(tmp_path, **machine)
    m.owner.reference_valid = True
    m.owner._remember('T1B', 'route')
    m.keep = m.objects['kctrl_filament_keep'] = Keep(m) if keep is True else keep
    m.plan()
    if adopt:
        m.owner.adopt_kept_reference()
    else:
        m.ready_gcode_handlers['ACCURATE_G28'](Gcmd())
    m.owner.reference_ready(Gcmd())
    return m


def extrusions(m):
    return [line for line in m.commands() if line.startswith('G1 E')]


def test_nothing_is_pushed_but_what_the_end_pulled(tmp_path):
    m = kept_start(tmp_path)
    m.finish()
    sent = m.commands()
    assert m.owner.phase == 'complete' and m.owner.get_status()['no_purge'] is True
    assert extrusions(m) == ['G1 E3.000 F1800']
    assert ('stock_T',) not in m.events and not any(e[0] == 'buffer' for e in m.events)
    # The file's temperature, the CFS in PRINT mode, the bed, then out.
    order = [sent.index(line) for line in (
        'G1 Y305 F6000', 'M109 S195.000', 'BOX_ERROR_CLEAR', SOAK, 'G1 E3.000 F1800',
        'G1 Y291.5 F15000', 'G1 Y273 F15000')]
    assert order == sorted(order) and sent.count('G1 Y291.5 F15000') == 3
    assert m.events.index(('mode', 1, 'PRINT', 'B')) < m.events.index(('gcode', SOAK))
    assert m.position[:3] == pytest.approx([185.5, 273., 35.1])
    # The bookkeeping the T of the file and the end rely on, as after a purge.
    assert m.commits() == [('commit', 'T1B', 'T1B')] and m.action.box_save.last_cmd == 'T1B'
    assert m.change.last == {'tool': 'T0', 'outcome': 'start', 'slot': 'T1B', 'temp': 195.}
    assert m.owner.head['slot'] == 'T1B' and m.keep.skipped == ['T1B']
    assert m.timers == [] or all(t[0] != m.owner._watchdog for t in m.timers)
    assert m.abs_xyz and m.abs_e and 'hot' not in m.owner.run


def test_a_long_bed_wait_is_not_a_material_timeout(tmp_path):
    m = kept_start(tmp_path)

    def wait(line):
        if line == SOAK:
            m.now += 800.
    m.callback = wait
    m.finish()
    assert m.owner.phase == 'complete'


def test_a_bed_that_never_comes_stops_the_start_out_of_the_bin(tmp_path):
    m = kept_start(tmp_path)
    m.objects['gcode_move'] = SimpleNamespace(reset_last_position=lambda: None)

    def fail(line):
        if line == SOAK:
            raise RuntimeError('plateau pas a 55 C en 900 s')
    m.callback = fail
    with pytest.raises(RuntimeError, match='plateau pas a 55'):
        m.finish()
    assert m.owner.phase == 'failed' and ('cool',) in m.events and extrusions(m) == []
    assert m.position[1] == 273. and not m.commits() and m.keep.skipped == []


@pytest.mark.parametrize('trigger, effect, expected', [
    (SOAK, lambda m: m.fire('gcode:cancel'), 'start_cancelled'),
    (SOAK, lambda m: m.data['filament_switch_sensor filament_sensor_2'].update(
        filament_detected=False), 'retained_filament_changed'),
    (SOAK, lambda m: m.data['box']['T1'].update(mode='0'), 'cfs_print_mode_lost'),
    ('M109', lambda m: setattr(m, 'ack', False), 'cfs_print_ack_missing'),
    (SOAK, lambda m: m.data['extruder'].update(target=0.), 'purge_temperature_changed')])
def test_a_fault_on_the_way_stops_like_the_purge_does(tmp_path, trigger, effect, expected):
    m = kept_start(tmp_path)
    m.callback = lambda line: effect(m) if line.startswith(trigger) else None
    with pytest.raises(RuntimeError, match=expected):
        m.finish()
    assert extrusions(m) == [] and not m.commits() and m.data['extruder']['target'] == 0


def purged(m):
    said = Gcmd()
    m.owner.material(said)
    assert m.commands().count(PUSH) == 7 and SOAK not in m.commands()
    assert m.owner.get_status()['no_purge'] is False and m.keep.skipped == []
    return ' '.join(said.messages)


def test_a_probed_plate_purges(tmp_path):
    assert 'plateau a ete palpe' in purged(kept_start(tmp_path, adopt=False))


def test_a_handled_filament_purges(tmp_path):
    m = kept_start(tmp_path)
    m.owner._sever('box_quit_material')
    assert 'filament manipule' in purged(m)


def test_no_ticket_purges_and_says_why_or_nothing(tmp_path):
    m = kept_start(tmp_path, keep=Keep(None, ticket=False, why='une autre bobine est demandee'))
    assert 'purge faite quand meme (une autre bobine est demandee)' in purged(m)
    folder = tmp_path / 'off'
    folder.mkdir()
    assert 'quand meme' not in purged(kept_start(folder, keep=Keep(None, ticket=False)))


def test_another_slot_still_changes_through_the_stock_t(tmp_path):
    m = kept_start(tmp_path, route='T1A')
    said = Gcmd()
    m.owner.material(said)
    assert m.owner.run['branch'] == 'change' and m.events.count(('stock_T',)) == 1
    assert m.keep.asked and 'quand meme' in ' '.join(said.messages)


def test_without_the_module_the_start_purges(tmp_path):
    m = base.Machine(tmp_path)
    m.referenced()
    m.finish()
    assert m.commands().count(PUSH) == 7


def test_the_real_switches_and_the_real_start_agree(tmp_path):
    p = Panel().all_on().kept_end()
    m = kept_start(tmp_path, keep=p.filament)
    m.position[3] = p.e
    m.finish()
    assert extrusions(m) == ['G1 E3.000 F1800']
    status = p.filament.get_status(p.now)
    assert status['skipped_count'] == 1 and status['ticket'] is None and status['no_purge'] is True


def test_the_bed_is_waited_for_once():
    b = ft.Bed()
    b.run('KCTRL_BED_SOAK_ARM', TARGET='60')
    b.soak(KEEP='1')
    at = b.now
    assert at >= b.began + 29. + 25. and b.keep.get_status()['soaking'] is not None
    b.pause(b.now + 5.)
    at = b.now
    b.soak()
    assert b.now == at and b.keep.get_status()['soaking'] is None
    assert b.keep.get_status()['soak_count'] == 1


def test_manifest_is_current_and_builds_on_what_is_in_service():
    saved = json.loads((PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
    assert saved == deploy.manifest()
    service = json.loads((ft.PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
    files = {entry['name']: entry for entry in saved['files']}
    old = {entry['name']: entry['sha256'] for entry in service['files']}
    for name in ('kctrl_z_keep.py', 'kctrl_filament_keep.py'):
        assert files[name]['before_sha256'] == old[name]
    assert files['kctrl_start.py']['before_sha256'] == \
        service['protected'][deploy.EXTRAS + 'kctrl_start.py']
    assert saved['protected'][deploy.EXTRAS + 'kctrl_end.py'] == old['kctrl_end.py']
    assert saved['protected'][deploy.CONFIG + deploy.MACRO] == old[deploy.MACRO]
