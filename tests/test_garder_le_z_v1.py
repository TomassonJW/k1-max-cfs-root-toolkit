"""garder-le-z-v1 (ADR-088, document 120): keep the Z of a finished print.

Four things are pinned here, without any printer transport:

- every test of relay-grip-v3, and through it of every earlier start, is
  rerun on the new start module;
- the start module counts a kept reference only in its planned phase, with a
  reference never lost since, and then skips the contact temperature check;
- the mode itself (kctrl_z_keep): the Mainsail switch, the end that keeps the
  motors on, and every way the Z is lost or doubted turning the mode off;
- START_PRINT rendered with Jinja the way Klipper renders it, on both paths,
  from the very bytes the installer writes.
"""

import ast
import importlib
import importlib.util
import json
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace

import jinja2
import pytest

import test_bin_front_guard_v1 as front
import test_relay_grip_v3 as relay
import test_retained_start_integration as base
from test_retained_start_integration import Gcmd

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/k1-control-v1/garder-le-z-v1'
MACRO = 'k1-control-owned-start-print-v2.cfg'
NAME = '_garder_le_z'
package = ModuleType(NAME)
package.__path__ = [str(PACKAGE)] + relay.package.__path__
sys.modules[NAME] = package
module = importlib.import_module(NAME + '.kctrl_start')
policy = importlib.import_module(NAME + '.kctrl_start_policy')
keep_module = importlib.import_module(NAME + '.kctrl_z_keep')
spec = importlib.util.spec_from_file_location('garder_le_z_deploy', PACKAGE / 'deploy.py')
deploy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deploy)

ADAPTED = ('test_rerun_revision_and_grammar',)
RERUN = {name: value for name, value in vars(relay).items()
         if name.startswith('test_') and name not in ADAPTED}
globals().update(RERUN)
pytest_generate_tests = relay.pytest_generate_tests

PROFILE = 'k1_p001_t055_r001_n11x11'


@pytest.fixture(autouse=True)
def new_module(monkeypatch, request):
    monkeypatch.setattr(relay, 'module', module)
    monkeypatch.setattr(front, 'module', module)
    monkeypatch.setattr(front, 'policy', policy)
    monkeypatch.setattr(front, 'PACKAGE', relay.PACKAGE)
    monkeypatch.setattr(front, 'Guard', relay.guard.KctrlPurgeGuard)
    front.adopt(monkeypatch, request)


def test_rerun_revision_and_grammar(tmp_path):
    assert len(RERUN) >= 170 and relay.module is module and base.module is module
    m = relay.printing(tmp_path)
    status = m.owner.get_status()
    assert status['revision'] == 'garder-le-z-v1' and status['kept_reference'] is False
    for name in ('kctrl_start.py', 'kctrl_z_keep.py'):
        ast.parse((PACKAGE / name).read_text(encoding='utf-8'), feature_version=(3, 8))


# ---------------------------------------------------------------------------
# The start module: a kept reference stands for a fresh one, nothing else does
# ---------------------------------------------------------------------------

def hot(m):
    """Just after a print: the nozzle is far above any contact temperature."""
    m.data['extruder'].update(temperature=180., target=0.)


def test_a_kept_reference_starts_without_contact_even_hot(tmp_path):
    m = base.Machine(tmp_path)
    m.owner.reference_valid = True       # the previous job measured it
    hot(m)
    m.plan()
    m.owner.adopt_kept_reference()
    m.owner.reference_ready(Gcmd())
    assert m.owner.phase == 'referenced' and m.owner.get_status()['kept_reference'] is True
    assert ('reference',) not in m.events


def test_without_adoption_the_old_reference_still_counts_for_nothing(tmp_path):
    m = base.Machine(tmp_path)
    m.owner.reference_valid = True
    m.plan()
    with pytest.raises(RuntimeError, match='fresh_reference_missing'):
        m.owner.reference_ready(Gcmd())


def test_a_hot_nozzle_still_refuses_a_contact_reference(tmp_path):
    m = base.Machine(tmp_path)
    m.plan()
    m.ready_gcode_handlers['ACCURATE_G28'](Gcmd())
    hot(m)
    with pytest.raises(RuntimeError, match='contact_temperature_not_confirmed'):
        m.owner.reference_ready(Gcmd())


def test_a_lost_reference_is_never_adopted(tmp_path):
    m = base.Machine(tmp_path)
    m.owner.reference_valid = True
    m.plan()
    m.fire('stepper_enable:motor_off')
    with pytest.raises(module.StartRefused, match='kept_reference_lost'):
        m.owner.adopt_kept_reference()
    assert m.owner.phase == 'failed' and ('cool',) in m.events


@pytest.mark.parametrize('homed', ['', 'xy'])
def test_adoption_needs_the_three_axes(tmp_path, homed):
    m = base.Machine(tmp_path)
    m.owner.reference_valid = True
    m.plan()
    m.data['toolhead']['homed_axes'] = homed
    with pytest.raises(module.StartRefused, match='axes_not_referenced'):
        m.owner.adopt_kept_reference()


def test_adoption_only_inside_a_planned_start(tmp_path):
    m = base.Machine(tmp_path)
    m.owner.reference_valid = True
    with pytest.raises(module.StartRefused):
        m.owner.adopt_kept_reference()
    assert m.owner.reference == 0


def test_an_accurate_g28_outside_a_start_tells_the_mode(tmp_path):
    m = base.Machine(tmp_path)
    doubts = []
    lookup = m.lookup_object
    m.lookup_object = lambda key: (SimpleNamespace(doubt=doubts.append)
                                   if key == 'kctrl_z_keep' else lookup(key))
    m.ready_gcode_handlers['ACCURATE_G28'](Gcmd())
    assert doubts == ['ACCURATE_G28 hors depart']
    m.plan()
    m.ready_gcode_handlers['ACCURATE_G28'](Gcmd())
    assert doubts == ['ACCURATE_G28 hors depart']        # the start's own: nothing


# ---------------------------------------------------------------------------
# The mode
# ---------------------------------------------------------------------------

class Status:
    def __init__(self, data):
        self.data = data

    def get_status(self, eventtime=None):
        return self.data


class Printer:
    """Klipper, reduced to what kctrl_z_keep reads and calls."""
    NEVER = float('inf')

    def __init__(self):
        self.now = 100.
        self.handlers, self.objects, self.commands, self.mux = {}, {}, {}, {}
        self.scripts, self.said, self.motor_offs, self.adopted = [], [], [], []
        self.data = {
            'print_stats': {'state': 'standby', 'filename': 'cube.gcode'},
            'kctrl_end': {'phase': 'idle', 'reason': '', 'pending': False, 'failure': ''},
            'kctrl_start': {'phase': 'idle', 'reference_valid': True},
            'toolhead': {'homed_axes': 'xyz'},
            'gcode_macro xyz_ready': {'z_ready': 1},
            'gcode_macro START_PRINT': {'active_profile': PROFILE},
            'save_variables': {'variables': {'z_' + PROFILE: .11}},
            'gcode_move': {'homing_origin': [0., 0., .11, 0.]},
        }
        for name, value in self.data.items():
            self.objects[name] = Status(value)
        self.objects['gcode'] = self
        self.objects['display_status'] = SimpleNamespace(message=None)
        self.heaters_off = 0
        self.objects['heaters'] = SimpleNamespace(turn_off_all_heaters=self._heaters_off)
        self.objects['toolhead'].wait_moves = lambda: self.scripts.append('wait_moves')
        self.adopt_error = None
        self.objects['kctrl_start'].adopt_kept_reference = self._adopt
        self.commands['M84'] = lambda gcmd: self._motors_off('M84')
        self.commands['M18'] = lambda gcmd: self._motors_off('M18')
        self.timer = None
        self.keep = keep_module.load_config(self)
        self.fire('klippy:connect')

    # config, reactor and gcode, as Klipper offers them
    def get_printer(self): return self
    def get_reactor(self): return self
    def monotonic(self): return self.now
    def config_error(self, text): return RuntimeError(text)
    def lookup_object(self, name): return self.objects[name]
    def add_object(self, name, obj):
        assert name not in self.objects
        self.objects[name] = obj
    def register_event_handler(self, event, handler):
        self.handlers.setdefault(event, []).append(handler)
    def fire(self, event, *args):
        for handler in self.handlers.get(event, []):
            handler(*args)
    def register_timer(self, fn, when):
        self.timer = [fn, when]
        return self.timer
    def update_timer(self, timer, when): timer[1] = when
    def tick(self, seconds=1.):
        self.now += seconds
        if self.timer[1] <= self.now:
            self.timer[1] = self.timer[0](self.now)
    def register_command(self, name, handler, desc=None):
        old = self.commands.pop(name, None)
        if handler is not None:
            self.commands[name] = handler
        return old
    def register_mux_command(self, cmd, key, value, func, desc=None):
        self.mux[(cmd, key, value)] = func
    def respond_info(self, text): self.said.append(text)
    def run_script_from_command(self, text):
        self.scripts.append(text)
        if text == 'G28 X Y':
            self.fire('homing:home_rails_end', None,
                      [SimpleNamespace(get_name=lambda n=n: n) for n in ('stepper_x', 'stepper_y')])

    def _motors_off(self, name):
        self.motor_offs.append(name)
        self.data['toolhead']['homed_axes'] = ''
        self.data['kctrl_start']['reference_valid'] = False
        self.fire('stepper_enable:motor_off', 0.)

    def _heaters_off(self): self.heaters_off += 1

    def _adopt(self):
        if self.adopt_error:
            raise RuntimeError(self.adopt_error)
        self.adopted.append(self.data['kctrl_start']['phase'])

    # helpers
    def gcmd(self, **params):
        printer = self

        class Command(Gcmd):
            def get_int(self, key, default=None, **bounds):
                return int(self.params[key]) if key in self.params else default
            def get_float(self, key, default=None, **bounds):
                return float(self.params[key]) if key in self.params else default
            def respond_info(self, text):
                printer.said.append(text)
        return Command(**params)

    def switch(self, value):
        self.mux[('SET_PIN', 'PIN', 'garder_le_z')](self.gcmd(VALUE='%.2f' % value))

    def run(self, name, **params):
        return self.commands[name](self.gcmd(**params))

    def status(self): return self.keep.get_status()
    def display(self): return self.objects['display_status'].message

    def print_job(self):
        self.data['print_stats']['state'] = 'printing'
        self.tick()

    def normal_end(self):
        """kctrl_end finalizing a normal end: its M84, then complete."""
        self.data['kctrl_end'].update(phase='finalizing', reason='fin', pending=True)
        self.run('M84')
        self.data['kctrl_end'].update(phase='complete', pending=False)
        self.data['print_stats']['state'] = 'complete'
        self.tick()

    def armed(self):
        self.switch(1)
        self.print_job()
        self.normal_end()
        assert self.status()['state'] == 'armed'
        return self


def test_off_at_every_klipper_start_and_drawn_as_a_switch():
    p = Printer()
    status = p.status()
    assert status['state'] == 'off' and status['value'] == 0. and status['installed'] is True
    assert p.objects['output_pin garder_le_z'] is p.keep
    assert ('SET_PIN', 'PIN', 'garder_le_z') in p.mux


def test_switched_on_at_rest_the_next_start_still_presses_the_plate():
    p = Printer()
    p.switch(1)
    assert p.status()['state'] == 'waiting' and p.status()['value'] == 1.
    assert p.status()['next_start'] == 'palpe' and 'buse propre' in p.display()


def test_a_normal_end_keeps_motors_and_z():
    p = Printer().armed()
    assert p.motor_offs == []
    status = p.status()
    assert status['next_start'] == 'sans palpage'
    assert status['kept'] == {'profile': PROFILE, 'z': .11, 'saved_z': .11, 'end_z': .11,
                              'carried': True, 'file': 'cube.gcode'}
    assert 'pas de nettoyage' in p.display()
    p.tick(3600.)                    # hours later, still there
    assert p.status()['state'] == 'armed'


def test_switched_on_during_a_print_keeps_that_print_s_z():
    p = Printer()
    p.data['print_stats']['state'] = 'printing'
    p.switch(1)
    assert 'impression en cours' in p.display()
    p.normal_end()
    assert p.status()['state'] == 'armed' and p.motor_offs == []


def test_a_babystep_is_carried_within_a_tenth():
    p = Printer()
    p.switch(1)
    p.print_job()
    p.data['gcode_move']['homing_origin'][2] = .14
    p.normal_end()
    assert p.status()['kept']['z'] == pytest.approx(.14)
    assert 'garde' in p.display()


def test_a_z_offset_far_from_the_profile_is_not_carried():
    p = Printer()
    p.switch(1)
    p.print_job()
    p.data['gcode_move']['homing_origin'][2] = .30
    p.normal_end()
    kept = p.status()['kept']
    assert kept['z'] == pytest.approx(.11) and kept['carried'] is False


def test_any_other_m84_stops_the_motors_and_the_mode():
    p = Printer().armed()
    p.run('M84')
    assert p.motor_offs == ['M84'] and p.status()['state'] == 'off'
    assert 'moteurs coupes' in p.status()['note'] and 'nettoyer la buse' in p.display()


def test_m18_too():
    p = Printer().armed()
    p.run('M18')
    assert p.motor_offs == ['M18'] and p.status()['state'] == 'off'


def test_off_mode_never_holds_the_end_m84():
    p = Printer()
    p.print_job()
    p.normal_end()
    assert p.motor_offs == ['M84'] and p.status()['state'] == 'off'


def test_a_cancelled_end_does_not_keep():
    p = Printer()
    p.switch(1)
    p.print_job()
    p.fire('gcode:cancel')
    assert p.status()['state'] == 'off' and 'annulee' in p.status()['note']
    p.data['kctrl_end'].update(phase='finalizing', reason='annulation', pending=True)
    p.run('M84')
    assert p.motor_offs == ['M84']


@pytest.mark.parametrize('job', ['error', 'cancelled', 'complete'])
def test_a_print_that_ends_without_its_normal_end_turns_the_mode_off(job):
    p = Printer()
    p.switch(1)
    p.print_job()
    p.data['print_stats']['state'] = job
    p.tick()
    assert p.status()['state'] == 'off' and job in p.status()['note']


def test_the_watch_waits_for_the_end_owner():
    p = Printer()
    p.switch(1)
    p.print_job()
    p.data['print_stats']['state'] = 'complete'
    p.data['kctrl_end']['pending'] = True
    p.tick()
    assert p.status()['state'] == 'waiting'


def test_an_end_whose_reference_is_gone_does_not_keep():
    p = Printer()
    p.switch(1)
    p.print_job()
    p.data['kctrl_start']['reference_valid'] = False
    p.normal_end()
    assert p.motor_offs == ['M84'] and p.status()['state'] == 'off'
    assert 'reference de depart perdue' in p.status()['note']


def test_a_stock_z_flag_down_is_never_kept():
    p = Printer()
    p.switch(1)
    p.print_job()
    p.data['gcode_macro xyz_ready']['z_ready'] = 0
    p.normal_end()
    assert p.motor_offs == ['M84'] and p.status()['state'] == 'off'


def z_homing(p, phase='idle'):
    p.data['kctrl_start']['phase'] = phase
    p.fire('homing:home_rails_end', None, [SimpleNamespace(get_name=lambda: 'stepper_z')])


def test_a_z_homing_outside_a_start_drops_a_kept_z():
    p = Printer().armed()
    z_homing(p)
    assert p.status()['state'] == 'off' and 'hors depart' in p.status()['note']


def test_a_z_homing_at_rest_before_any_print_keeps_the_mode_waiting():
    p = Printer()
    p.switch(1)
    z_homing(p)                      # a calibration, say: the next start presses anyway
    assert p.status()['state'] == 'waiting'


def test_the_start_s_own_contact_is_not_a_doubt():
    p = Printer()
    p.switch(1)
    p.print_job()
    z_homing(p, 'planned')
    assert p.status()['state'] == 'waiting'


def test_shutdown_forgets_everything():
    p = Printer().armed()
    p.fire('klippy:shutdown')
    assert p.status()['state'] == 'off' and p.status()['kept'] is None


def test_switching_off_clears_its_own_message_only():
    p = Printer().armed()
    p.switch(0)
    assert p.status()['state'] == 'off' and p.display() is None
    p.switch(1)
    p.objects['display_status'].message = 'Message du fichier'
    p.switch(0)
    assert p.display() == 'Message du fichier'


# The two start commands -----------------------------------------------------

def test_begin_on_a_kept_z_checks_it_before_anything_heats():
    p = Printer().armed()
    p.print_job()
    p.run('KCTRL_Z_KEEP_BEGIN', PATH='kept')
    assert p.status()['state'] == 'armed' and p.scripts == []


def test_begin_refuses_a_kept_z_that_is_gone():
    p = Printer().armed()
    p.data['toolhead']['homed_axes'] = ''
    with pytest.raises(RuntimeError, match='Z garde perdu'):
        p.run('KCTRL_Z_KEEP_BEGIN', PATH='kept')
    assert p.status()['state'] == 'off'


def test_begin_refuses_a_kept_path_without_a_kept_z():
    p = Printer()
    with pytest.raises(RuntimeError):
        p.run('KCTRL_Z_KEEP_BEGIN', PATH='kept')
    p.switch(1)
    with pytest.raises(RuntimeError):
        p.run('KCTRL_Z_KEEP_BEGIN', PATH='kept')


def test_begin_waiting_says_the_nozzle_must_be_clean():
    p = Printer()
    p.switch(1)
    p.run('KCTRL_Z_KEEP_BEGIN', PATH='probe')
    assert p.status()['state'] == 'waiting' and 'buse propre' in p.said[-1]


def test_begin_off_says_nothing():
    p = Printer()
    p.run('KCTRL_Z_KEEP_BEGIN', PATH='probe')
    assert p.said == [] and p.status()['state'] == 'off'


def test_a_stale_print_from_a_kept_z_refuses_the_next_start():
    p = Printer().armed()
    p.keep.state = 'in_use'          # its end never came
    with pytest.raises(RuntimeError, match='nettoyer la buse'):
        p.run('KCTRL_Z_KEEP_BEGIN', PATH='probe')
    assert p.status()['state'] == 'off'


def test_use_homes_x_and_y_only_and_hands_the_reference_over():
    p = Printer().armed()
    p.print_job()
    p.data['kctrl_start']['phase'] = 'planned'
    p.run('KCTRL_Z_KEEP_USE')
    assert p.scripts == ['G28 X Y', 'wait_moves'] and p.adopted == ['planned']
    assert p.status()['state'] == 'in_use' and p.status()['used_count'] == 1
    assert p.motor_offs == []
    # Its own normal end keeps it again.
    p.normal_end()
    assert p.status()['state'] == 'armed' and p.status()['armed_count'] == 2


def test_use_refused_cools_and_turns_the_mode_off():
    p = Printer().armed()
    p.data['kctrl_start']['phase'] = 'planned'
    p.adopt_error = 'kept_reference_lost'
    with pytest.raises(RuntimeError, match='chauffes coupees'):
        p.run('KCTRL_Z_KEEP_USE')
    assert p.heaters_off == 1 and p.status()['state'] == 'off'


def test_use_outside_a_planned_start_does_not_home():
    p = Printer().armed()
    with pytest.raises(RuntimeError):
        p.run('KCTRL_Z_KEEP_USE')
    assert p.scripts == [] and p.adopted == []


def test_console_command_and_messages_are_plain():
    p = Printer()
    p.run('KCTRL_Z_KEEP', ENABLE='1')
    p.run('KCTRL_Z_KEEP')
    p.run('KCTRL_Z_KEEP', ENABLE='0')
    assert p.status()['state'] == 'off'
    p = Printer().armed()
    p.run('M84')
    for text in p.said + [p.display()]:
        assert text.isascii() and "'" not in text and not text.startswith('!!'), text


# ---------------------------------------------------------------------------
# START_PRINT, rendered from the bytes the installer writes
# ---------------------------------------------------------------------------

ENV = jinja2.Environment('{%', '%}', '{', '}', extensions=['jinja2.ext.do'])


class Raised(Exception):
    pass


def start_body():
    text = deploy.new_bytes(MACRO).decode()
    begin = text.index('[gcode_macro START_PRINT]\n')
    block = text[begin:text.find('\n[', begin + 1)]
    body = block.split('\ngcode:\n', 1)[1]
    return '\n'.join(line[2:] if line.startswith('  ') else line for line in body.splitlines())


def render(keep=None, saved=.11):
    box = {'T%d' % n: {'state': 'connect' if n < 3 else 'None',
                       'material_type': ['PLA', 'PLA', 'PLA', 'PLA'],
                       'color_value': ['0'] * 4} for n in range(1, 5)}
    printer = {
        'gcode_macro _KCTRL_START_CONF': {'plate_id': 1, 'probe_rev': 1, 'x_count': 11,
                                          'y_count': 11, 'band_tolerance_c': 5,
                                          'soak_seconds': 20, 'probe_contact_c': 100},
        'kctrl_slot_map': {'initial_logical': 'T1A', 'initial_note': '', 'map': {'T1A': 'T1B'},
                           'match': {}, 'match_notes': [], 'job_count': 0, 'job_file': 'a',
                           'material_temp': {'PLA': 200}, 'material_temp_error': '',
                           'error': ''},
        'kctrl_print_gate': {},
        'toolhead': {'estimated_print_time': 100.},
        'save_variables': {'variables': {'z_' + PROFILE: saved}},
        'bed_mesh': {'profiles': {PROFILE: {}}},
        'box': box,
    }
    if keep is not None:
        printer['kctrl_z_keep'] = keep

    def raise_error(text):
        raise Raised(text)
    text = ENV.from_string(start_body()).render(
        params={'BED_TEMP': '55', 'EXTRUDER_TEMP': '200'}, printer=printer,
        action_respond_info=lambda text: '', action_raise_error=raise_error)
    return [line.strip() for line in text.splitlines()
            if line.strip() and not line.strip().startswith('#')]


def armed_status(z=.13, profile=PROFILE):
    return {'state': 'armed', 'kept': {'profile': profile, 'z': z}}


def test_a_start_without_the_module_or_mode_presses_the_plate_as_before():
    for keep in (None, {'state': 'off', 'kept': None}, {'state': 'waiting', 'kept': None}):
        lines = render(keep)
        assert 'KCTRL_Z_KEEP_BEGIN PATH=probe' in lines
        assert 'KCTRL_Z_KEEP_USE' not in lines
        assert any(line.startswith('CX_ROUGH_G28 ') for line in lines)
        assert 'ACCURATE_G28' in lines and 'SET_GCODE_OFFSET_BASE Z=0.11 MOVE=0' in lines


def test_a_start_on_a_kept_z_never_presses_the_plate():
    lines = render(armed_status())
    assert 'KCTRL_Z_KEEP_BEGIN PATH=kept' in lines and 'KCTRL_Z_KEEP_USE' in lines
    # The only probe guard line left is the cleanup at the top of every start.
    assert not [line for line in lines if 'G28' in line or 'PROBE_GUARD_ON' in line]
    assert lines.count('_KCTRL_PROBE_GUARD_OFF') == 1
    # The Z it ended with, for the same profile, everywhere the start checks it.
    assert 'SET_GCODE_OFFSET_BASE Z=0.13 MOVE=0' in lines
    assert 'SET_GCODE_VARIABLE MACRO=START_PRINT VARIABLE=active_z VALUE=0.13' in lines
    # Order: plan, check, ..., X/Y, then the same mesh load and checks as before.
    order = [lines.index(line) for line in (
        'KCTRL_START_PLAN SLOT=T1B INDEX=0 TEMP=200.0', 'KCTRL_Z_KEEP_BEGIN PATH=kept',
        'M190 S55.0', 'KCTRL_Z_KEEP_USE', 'BED_MESH_PROFILE LOAD=' + PROFILE,
        'KCTRL_START_REFERENCE_READY')]
    assert order == sorted(order)


def test_a_kept_z_of_another_profile_takes_that_profile_s_own_z():
    lines = render(armed_status(z=.5, profile='k1_p001_t065_r001_n11x11'))
    assert 'KCTRL_Z_KEEP_USE' in lines and 'SET_GCODE_OFFSET_BASE Z=0.11 MOVE=0' in lines


def test_the_edits_are_the_only_change_and_the_section_is_declared():
    before = deploy.old_bytes(MACRO).decode().splitlines()
    after = deploy.new_bytes(MACRO).decode().splitlines()
    assert [line for line in before if line not in after] == []
    assert after.count('[kctrl_z_keep]') == 1
    assert after.index('[kctrl_z_keep]') < after.index('[kctrl_start]')


def test_manifest_is_current_and_names_the_new_file():
    saved = json.loads((PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
    assert saved == deploy.manifest()
    files = {entry['name']: entry for entry in saved['files']}
    assert files['kctrl_z_keep.py']['before_sha256'] is None
    assert files['kctrl_start.py']['before_sha256'] == json.loads(
        (ROOT / 'packages/k1-control-v1/relay-grip-v3/manifest.json').read_text())['files'][0]['sha256']
