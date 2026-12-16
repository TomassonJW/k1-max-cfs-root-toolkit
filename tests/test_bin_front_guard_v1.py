"""bin-front-guard-v1 (ADR-087, document 119): the bed driven into the bin.

16 December 2026, 12:20: a failed spool change is retried from the screen. The
stock RESUME raises the bed by the lift of an older pause, goes back to the
stop point of the change, X210 Y291.5 in front of the bin, and the file then
raises the bed from 35 to 2 mm. The accident is replayed with the installed
code, then with this package. Every earlier envelope, guard, start, relay and
resume test is rerun on the new files.
Software validation only, no printer transport.
"""

import ast
import importlib
import importlib.util
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace

import pytest

import test_kctrl_bin_motion as motion_tests
import test_kctrl_cold_push_guard as cold_tests
import test_kctrl_purge_guard as guard_tests
import test_resilience_resume as prev
import test_retained_start_policy as policy_tests
from test_resilience_resume import PARAM, STOP, assert_plain, printing

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/k1-control-v1/bin-front-guard-v1'
NAME = '_bin_front_guard'
package = ModuleType(NAME)
package.__path__ = [str(PACKAGE)] + prev.package.__path__[1:]
sys.modules[NAME] = package
module = importlib.import_module(NAME + '.kctrl_start')
policy = importlib.import_module(NAME + '.kctrl_start_policy')
Guard = importlib.import_module(NAME + '.kctrl_purge_guard').KctrlPurgeGuard
INSTALLED, INSTALLED_POLICY, INSTALLED_PACKAGE = prev.module, prev.policy, prev.PACKAGE

# Rewritten below: the stock park before the bin is now left first.
PLAIN = 'test_plain_pause_resumes_through_the_stock_macro_untouched'
ADAPTED = (PLAIN, 'test_every_earlier_start_test_is_rerun_on_this_module',
           'test_status_exposes_revision_recovery_head_rest_and_relay',
           'test_python38_grammar')
RERUN = {name: value for name, value in vars(prev).items()
         if name.startswith('test_') and name not in ADAPTED}
globals().update(RERUN)
pytest_generate_tests = prev.pytest_generate_tests

# The same for the envelope and the two guard suites, under their own names.
# The byte comparison with the cold guard's own parent does not apply here.
LOW = {}
for suite in (policy_tests, guard_tests, cold_tests, motion_tests):
    for name, value in vars(suite).items():
        if name.startswith('test_') and name != 'test_candidate_only_adds_to_the_installed_guard':
            LOW['%s__%s' % (name, suite.__name__[5:])] = value
globals().update(LOW)

PARK = (210., 291.5, 35.05)                          # the stop point of 16 December
EXTRUDER = SimpleNamespace(check_move=lambda move: None, get_heater=lambda: None)
LAYER = 1.964                                        # where the file sent the bed
STALE = 13.168                                       # the lift left by the night's relay
BEFORE = 'purge_bed_raised_in_front_of_bin'


@pytest.fixture(autouse=True)
def new_module(monkeypatch, request):
    adopt(monkeypatch, request)


def adopt(monkeypatch, request):
    """Point every suite at this module; a later package patches it first."""
    monkeypatch.setattr(prev, 'module', module)
    monkeypatch.setattr(prev, 'policy', policy)
    monkeypatch.setattr(prev, 'PACKAGE', PACKAGE)
    monkeypatch.setattr(policy_tests, 'policy', policy)
    monkeypatch.setattr(motion_tests, 'policy', policy)
    monkeypatch.setattr(guard_tests, 'Guard', Guard)
    monkeypatch.setattr(cold_tests, 'Guard', Guard)
    # That older suite was written before the guard also held the extruder.
    lookup = guard_tests.Printer.lookup_object
    monkeypatch.setattr(guard_tests.Printer, 'lookup_object', lambda self, name: (
        EXTRUDER if name == 'extruder' else lookup(self, name)))
    init = guard_tests.Printer.__init__

    def with_extruder(self):
        init(self)
        self.toolhead.get_extruder = lambda: EXTRUDER
    monkeypatch.setattr(guard_tests.Printer, '__init__', with_extruder)
    prev.adopt(monkeypatch)
    publish_front(monkeypatch)
    if getattr(request, 'param', 'absent') == 'installed':
        prev._install_everywhere(monkeypatch)


def publish_front(monkeypatch):
    """Every fake machine publishes what the new guard publishes."""
    original = prev.base.Machine.__init__

    def __init__(self, *args, **kwargs):
        original(self, *args, **kwargs)
        self.objects['kctrl_purge_guard'] = SimpleNamespace(get_status=lambda _: {
            'installed': True, 'bin_latched': self.envelope.latched,
            'bin_front': getattr(self.envelope, 'front', None)})
    monkeypatch.setattr(prev.base.Machine, '__init__', __init__)


# The envelope.

def walk(envelope, *points):
    for start, end in zip(points, points[1:]):
        envelope.commit(envelope.check(list(start), list(end)))
    return envelope


def test_the_accident_passed_the_installed_envelope_and_is_refused_now():
    points = ((210., 273., 35.05), PARK)
    down = (210., 291.5, LAYER)
    assert walk(INSTALLED_POLICY.PurgeEnvelope(), *points).check(PARK, down) is False
    envelope = walk(policy.PurgeEnvelope(), *points)
    assert envelope.latched is False and envelope.front is True
    with pytest.raises(policy.StartRefused, match=BEFORE):
        envelope.check(PARK, down)
    # The way out stays open, and the bed comes back up from there.
    walk(envelope, PARK, (210., 273., 35.05), (210., 273., LAYER), (150., 150., LAYER))
    assert envelope.front is False


def test_small_steps_do_not_get_round_the_refusal():
    envelope = walk(policy.PurgeEnvelope(), (210., 273., 35.05), PARK)
    z = PARK[2]
    with pytest.raises(policy.StartRefused, match=BEFORE):
        while z > 25.:
            walk(envelope, (210., 291.5, z), (210., 291.5, z - 1.))
            z -= 1.
    assert z - 1. < 30. <= z


@pytest.mark.parametrize('end', [(190., 285., .3), (200., 240., 5.), (100., 291.5, 5.)])
def test_a_diagonal_that_raises_the_bed_before_the_bin_is_refused(end):
    with pytest.raises(policy.StartRefused, match=BEFORE):
        policy.PurgeEnvelope().check(PARK, end)


def test_a_bed_only_just_lowered_does_not_come_up_either():
    envelope = walk(policy.PurgeEnvelope(), (210., 273., 33.), (210., 291.5, 33.))
    assert envelope.front is False
    with pytest.raises(policy.StartRefused, match=BEFORE):
        envelope.check((210., 291.5, 33.), (210., 291.5, LAYER))


@pytest.mark.parametrize('points', [
    # A print or a mesh in that corner of the plate, entered low.
    ((170., 295., .3), (230., 295., .3), (200., 285., .3), (200., 285., 5.), (208., 295., 5.),
     (208., 295., 0.)),
    # A part around 30 mm high there, Z hops included.
    ((190., 285., 29.8), (190., 285., 30.6), (200., 290., 30.6), (200., 290., 30.)),
    ((190., 285., 29.8), (190., 285., 30.6), (200., 290., 30.6), (200., 290., 29.8)),
    # A higher part there, layer after layer.
    ((190., 285., 48.), (200., 290., 48.4), (200., 290., 48.2)),
    # The bed going down there is never refused.
    ((210., 291.5, 2.), (210., 291.5, 50.)),
    # The real spool change of 16 December, 13:05: cutter, park, bin, exit.
    ((150., 150., 2.2), (150., 150., 35.03), (38., 305.6, 35.03), (38., 291.6, 35.03),
     (185.77, 291.6, 35.05), (185.77, 305.1, 35.05), (185.77, 295.1, 35.05),
     (185.77, 305.1, 35.05), (185.77, 291.6, 35.05), (185.77, 273.1, 35.06),
     (185.77, 273.1, 2.4), (120., 150., 2.4)),
    # Low beside the bin after it, then back in from the side.
    ((210., 291.5, 35.), (120., 291.5, 35.), (120., 291.5, 5.), (200., 291.5, 5.)),
    # Touching the exit line at constant X.
    ((200., 280., 40.), (200., 280., 2.)),
])
def test_everything_usual_still_passes(points):
    walk(policy.PurgeEnvelope(), *points)


def test_unknown_references_remember_nothing():
    envelope = walk(policy.PurgeEnvelope(), (210., 273., 35.05), PARK)
    envelope.commit(envelope.check(PARK, (210., 291.5, 5.), homed=False))
    assert envelope.front is False


def test_a_refused_move_changes_nothing():
    envelope = walk(policy.PurgeEnvelope(), (210., 273., 35.05), PARK)
    for _ in range(2):
        with pytest.raises(policy.StartRefused, match=BEFORE):
            envelope.check(PARK, (210., 273., LAYER))
        assert envelope.front is True


@pytest.mark.parametrize('value', [29., float('nan')])
def test_the_raised_height_is_never_under_the_clearance(value):
    with pytest.raises(ValueError):
        policy.PurgeEnvelope(raised_z=value)


# The guard: what a refusal does to the heat.

class Heater:
    def __init__(self, target):
        self.target = target

    def set_temp(self, value):
        self.target = value


class Printer(guard_tests.Printer):
    def __init__(self, state='printing'):
        super().__init__()
        self.state, self.now, self.timers = state, 100., []
        self.heaters = SimpleNamespace(
            heaters={'extruder': Heater(205.), 'heater_bed': Heater(55.)},
            turn_off_all_heaters=self.all_off)
        self.extruder = SimpleNamespace(check_move=None, get_heater=lambda: None)
        self.toolhead.get_extruder = lambda: self.extruder
        self.stats = SimpleNamespace(get_status=lambda _: {'state': self.state})

    def all_off(self):
        self.calls.append('heat_off')
        for heater in self.heaters.heaters.values():
            heater.set_temp(0.)

    def get_reactor(self):
        return self

    NEVER = float('inf')

    def monotonic(self):
        return self.now

    def register_timer(self, fn, when):
        self.timers.append([fn, when])
        return self.timers[-1]

    def update_timer(self, timer, when):
        timer[1] = when

    def lookup_object(self, name):
        return {'toolhead': self.toolhead, 'heaters': self.heaters, 'extruder': self.extruder,
                'print_stats': self.stats}[name]

    def wait(self, seconds):
        end = self.now + seconds
        while self.timers and self.timers[0][1] <= end:
            self.now = self.timers[0][1]
            self.timers[0][1] = self.timers[0][0](self.now)
        self.now = end

    def targets(self):
        return tuple(self.heaters.heaters[name].target for name in ('extruder', 'heater_bed'))


def guarded(state='printing'):
    printer = Printer(state)
    guard = Guard(SimpleNamespace(get_printer=lambda: printer))
    printer.handlers['klippy:ready']()
    return guard, printer


def refuse(printer):
    with pytest.raises(guard_tests.CommandError, match='proteger le bac'):
        guard_tests.move(printer, [210., 291.5, 35.05, 0.], [210., 291.5, 2.21, 0.])


@pytest.mark.parametrize('state', ['printing', 'paused'])
def test_a_refusal_during_a_print_keeps_the_bed_and_cuts_the_nozzle(state):
    guard, printer = guarded(state)
    refuse(printer)
    refuse(printer)
    assert printer.targets() == (0., 55.) and 'heat_off' not in printer.calls
    assert len(printer.timers) == 1
    printer.wait(600.)
    assert printer.targets() == (0., 55.)
    status = guard.get_status(0)
    assert status['bed_kept'] == 2 and status['denied'] == 2
    assert status['front_revision'] == 'bin-front-guard-v1' and status['bin_front'] is False


def test_a_print_stopped_by_the_refusal_does_not_leave_the_bed_hot():
    _, printer = guarded()
    refuse(printer)
    printer.state = 'error'
    printer.wait(5.)
    assert printer.targets() == (0., 0.) and printer.timers[0][1] == printer.NEVER


@pytest.mark.parametrize('state', ['cancelled', 'complete', 'standby'])
def test_an_end_or_a_cancel_keeps_its_own_heat(state):
    """The end sequence may still need the nozzle hot to cut."""
    _, printer = guarded()
    refuse(printer)
    printer.state = state
    printer.heaters.heaters['extruder'].set_temp(200.)
    printer.wait(60.)
    assert printer.targets() == (200., 55.) and 'heat_off' not in printer.calls


@pytest.mark.parametrize('state', ['standby', 'complete', 'cancelled', 'error', None])
def test_a_refusal_without_a_print_still_cuts_everything(state):
    _, printer = guarded(state)
    refuse(printer)
    assert printer.targets() == (0., 0.) and printer.timers == []


def broken_stats(printer):
    printer.stats = SimpleNamespace()


def broken_timer(printer):
    printer.register_timer = None


@pytest.mark.parametrize('broken', [broken_stats, broken_timer])
def test_any_doubt_cuts_everything(broken):
    _, printer = guarded()
    broken(printer)
    refuse(printer)
    assert printer.targets() == (0., 0.)


# The resume.

def accident(m):
    """The state at 12:18:59: filament loaded again, head at the bin park."""
    states = {'PAUSE_STATE': {'last_position': list(PARK) + [0.]}}
    m.objects['gcode_move'].saved_states = states
    resume_base, run = m.resume_base, m.run_script_from_command

    def back():
        m.stop_point = tuple(states['PAUSE_STATE']['last_position'][:3])
        resume_base()

    def script(text):
        if text.startswith('SET_GCODE_VARIABLE'):
            assert 'MACRO=PRINTER_PARAM VARIABLE=z_safe_pause' in text
            m.events.append(('gcode', text))
            m.data[PARAM]['z_safe_pause'] = float(text.split('VALUE=')[1])
            return
        run(text)
    m.resume_base, m.run_script_from_command = back, script
    m.stock_move(*PARK)
    m.stop_point = PARK
    m.data['pause_resume']['is_paused'] = True
    m.data['print_stats']['state'] = 'paused'
    m.data[PARAM].update(hotend_temp=200, z_safe_pause=STALE)
    m.flush_at_bin = True
    m.events.clear()
    return m


def heights(m):
    return [event[1][2] for event in m.events if event[0] == 'stock_move']


def test_the_accident_replayed_with_the_installed_code(tmp_path, monkeypatch):
    monkeypatch.setattr(prev, 'module', INSTALLED)
    monkeypatch.setattr(prev, 'policy', INSTALLED_POLICY)
    monkeypatch.setattr(prev, 'PACKAGE', INSTALLED_PACKAGE)
    prev.adopt(monkeypatch)
    m = accident(printing(tmp_path))
    m.press_resume()
    assert min(heights(m)) == pytest.approx(24.05)    # 24.03 in the log of 12:20:13
    assert tuple(m.position[:3]) == PARK and m.paused() is False
    m.stock_move(z=LAYER)                             # the file, at 12:20:16
    assert tuple(m.position[:3]) == (210., 291.5, LAYER) and m.refusals == 0


@pytest.mark.parametrize('params', [{}, {'STOCK': '1'}])
def test_the_accident_replayed_with_this_package(tmp_path, params):
    m = accident(printing(tmp_path))
    m.ready_gcode_handlers['RESUME'](m.gcmd(**params))
    assert m.paused() is False and m.refusals == 0
    assert min(heights(m)) == pytest.approx(35.05) and m.data[PARAM]['z_safe_pause'] == 0.
    assert tuple(m.position[:3]) == (210., 273., 35.05)
    m.stock_move(z=LAYER)
    assert m.refusals == 0 and ('cool',) not in m.events
    assert_plain(m.console)


def test_the_resume_is_protected_even_without_any_published_guard_state(tmp_path):
    m = accident(printing(tmp_path))
    del m.objects['kctrl_purge_guard']
    m.ready_gcode_handlers['RESUME'](m.gcmd(STOCK='1'))
    assert m.paused() is False and tuple(m.position[:3]) == (210., 273., 35.05)
    assert min(heights(m)) == pytest.approx(35.05)


def test_an_ordinary_pause_is_resumed_exactly_as_before(tmp_path):
    m = printing(tmp_path)
    states = {'PAUSE_STATE': {'last_position': list(STOP) + [0.]}}
    m.objects['gcode_move'].saved_states = states
    m.refill_mode = 'nothing'
    m.pause_print()
    m.press_resume()
    m.work()
    assert m.paused() is False and tuple(m.position[:3]) == STOP and m.refusals == 0
    assert states['PAUSE_STATE']['last_position'] == list(STOP) + [0.]
    assert not [line for line in m.commands() if line.startswith('SET_GCODE_VARIABLE')]


def test_a_pause_parked_elsewhere_is_left_to_the_stock_macro(tmp_path):
    getattr(prev, PLAIN)(tmp_path, False)


def test_a_pause_parked_before_the_bin_leaves_it_before_the_bed_rises(tmp_path):
    m = printing(tmp_path)
    m.refill_mode = 'nothing'
    m.pause_print(park=True)
    assert m.envelope.front is True and m.envelope.latched is False
    m.press_resume()
    m.work()
    assert m.paused() is False and tuple(m.position[:3]) == STOP and m.refusals == 0
    moves = [event for event in m.events if event[0] in ('gcode', 'stock_resume')]
    assert moves.index(('gcode', prev.EXIT)) < moves.index(('stock_resume',))


@pytest.mark.parametrize('position, kept', [
    ([210., 291.5, 35., 0.], False), ([210.27, 291.6, 35., 0.], False),
    ([185.5, 305., 35., 0.], False), ([210., 291.5, 2.21, 0.], False),
    ([100., 291.5, 35., 0.], True), ([200., 285., 50., 0.], True),
    ([200., 294., 1., 0.], True), ([200., 273., 35., 0.], True)])
def test_only_a_stop_point_of_the_stock_park_is_moved(tmp_path, position, kept):
    m = accident(printing(tmp_path))
    saved = m.objects['gcode_move'].saved_states['PAUSE_STATE']
    saved['last_position'] = list(position)
    m.owner._safe_return()
    assert saved['last_position'] == (position if kept else [position[0], 273.] + position[2:])


@pytest.mark.parametrize('lift, z, written', [
    (STALE, 35.05, [0.]), (48., 35.05, [0.]), (0., 35.05, []), (.9, 35.05, []),
    (48., 83.05, []), (48.4, 83.05, []), (48., 45.05, [10.])])
def test_the_stock_lift_never_exceeds_what_this_pause_lowered(tmp_path, lift, z, written):
    m = accident(printing(tmp_path))
    m.position[2] = z
    m.data[PARAM]['z_safe_pause'] = lift
    m.owner._safe_lift()
    sent = [float(line.split('VALUE=')[1]) for line in m.commands()
            if line.startswith('SET_GCODE_VARIABLE')]
    assert sent == pytest.approx(written)


@pytest.mark.parametrize('states', [None, {}, {'PAUSE_STATE': {}},
                                    {'PAUSE_STATE': {'last_position': [1., None, 2.]}}])
def test_an_unreadable_stop_point_leaves_the_stock_resume_alone(tmp_path, states):
    m = accident(printing(tmp_path))
    m.objects['gcode_move'].saved_states = states
    assert m.owner._pause_position() is None
    m.owner._safe_return()
    m.owner._safe_lift()
    assert m.commands() == [] and m.data[PARAM]['z_safe_pause'] == STALE


def test_a_failing_step_never_escapes_into_the_stock_relay(tmp_path, monkeypatch):
    """ADR-072: nothing of ours raises where the stock relay calls RESUME."""
    m = accident(printing(tmp_path))

    def broken(*args):
        raise RuntimeError('broken')
    for name in ('_leave_latched', '_safe_return', '_safe_lift'):
        monkeypatch.setattr(m.owner, name, broken)
    called = []
    m.owner.resume_hooks['RESUME'] = lambda gcmd: called.append('stock')
    m.owner._pass_resume(m.gcmd())
    assert called == ['stock'] and m.owner.in_resume == 0


def test_rerun_revision_and_grammar(tmp_path):
    assert len(RERUN) >= 110 and len(LOW) >= 35
    assert prev.module is module and prev.base.policy is policy
    m = printing(tmp_path)
    assert m.owner.get_status()['revision'] == 'bin-front-guard-v1'
    for path in PACKAGE.glob('kctrl_*.py'):
        ast.parse(path.read_text(encoding='utf-8'), feature_version=(3, 8))
