"""The REMBOBINER and DEBLOQUER buttons: what they send, and when they refuse."""
import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1] / 'packages/k1-control-v1'


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


END = load('kctrl_end_for_buttons', ROOT / 'cfs-unstable-slot-v9/kctrl_end.py')
BUT = load('kctrl_buttons_v1', ROOT / 'cfs-buttons-v1/kctrl_buttons.py')
REWIND = 'BOX_RETRUDE_PROCESS ADDR=1 NUM=B TRIGGER=MATERIAL'
CUT = ('[box] cut sensor state:1', '[box] cut to return OK', 'Cut sensor triggered.')


class Rig:
    def __init__(self, tubes=2, slots=0xE, head=True, state='standby', paused=False, active=False,
                 route=None, axes='', position=(296.5, 153.75, 150., 0.), cut=CUT, works=True,
                 material='000001', wakes=1, boom=None, phase='idle', inflight=False):
        self.now, self.ran, self.said, self.booked = 0., [], [], []
        self.tubes, self.slots, self.head, self.axes = {1: tubes, 2: 0}, slots, head, axes
        self.cut, self.works, self.wakes, self.boom = cut, works, wakes, boom
        self.slack = 0
        status = {'print_stats': {'state': state}, 'pause_resume': {'is_paused': paused},
                  'box': {'T1': {'material_type': ['-1', material, '000001', '000001']}}}
        self.status = dict(status, toolhead=None)
        action = SimpleNamespace(box_save=SimpleNamespace(last_cmd='x', last_cmd_tmp=None),
                                 update_filament_pos=self.book)
        self.objects = {n: SimpleNamespace(get_status=lambda t, n=n: self.status[n]) for n in status}
        self.objects['toolhead'] = SimpleNamespace(
            get_status=lambda t: {'homed_axes': self.axes, 'position': position})
        self.objects['box'].box_action = action
        self.objects['virtual_sdcard'] = SimpleNamespace(is_active=lambda: active)
        end = END.KctrlEnd.__new__(END.KctrlEnd)
        end.boxes, end.phase, end.inflight, end.swallow = 2, phase, inflight, None
        end._sensor_mask = lambda a, p: self.tubes[a] if p == 1 else (self.slots if a == 1 else 15)
        self.route = route
        end._head, end._route = (lambda: self.head), (lambda: self.route)
        end._status = lambda n: self.status[n]
        end.reactor = SimpleNamespace(monotonic=lambda: self.now, pause=self.pause)
        end.gcode = SimpleNamespace(run_script_from_command=self.script)
        end.printer = SimpleNamespace(lookup_object=lambda n, d=None: self.objects.get(n, d))
        end.clearer = END.ClearTube(end)
        end.run, end.refill_pending = None, False
        self.end = self.objects['kctrl_end'] = end
        self.commands = {}
        gcode = SimpleNamespace(register_command=self.commands.__setitem__,
                                register_output_handler=lambda h: setattr(self, 'output', h),
                                respond_info=self.said.append, run_script_from_command=self.script)
        self.objects['gcode'] = gcode
        printer = SimpleNamespace(
            lookup_object=lambda n, d=None: self.objects.get(n, d),
            get_reactor=lambda: end.reactor,
            register_event_handler=lambda n, h: setattr(self, 'ready', h))
        self.module = BUT.load_config(SimpleNamespace(get_printer=lambda: printer))
        self.ready()

    def book(self, *args):
        self.booked.append(args)
        self.route = None

    def pause(self, until):
        self.now = max(self.now, until)

    def script(self, text):
        self.ran.append(text)
        self.now += 1.
        if text == self.boom:
            raise RuntimeError('boom')
        if text == 'G28 X Y':
            self.axes = 'xy'
        if text == 'BOX_CUT_MATERIAL':
            for line in self.cut:
                self.output('// ' + line)
        if 'TRIGGER=BUFFER' in text or text.endswith('ACTION=RETRUDE'):
            self.slack += 1
            if self.slack >= self.wakes:
                self.slots |= 2
        if text == REWIND and self.works:
            self.tubes[1], self.head = 0, False

    def press(self, name):
        self.commands[name](None)
        return self.ran


HOT = ['BOX_CUT_MATERIAL', 'M400', 'M83', 'M221 S100', 'G1 E-20 F5000', 'M400', 'G1 E-15 F120',
       'BOX_SET_BOX_MODE ADDR=1 MODE=IDLE NUM=0',
       'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=1 ACTION=STOP', REWIND, 'M400']


def test_from_the_head_it_replays_the_manoeuvre_of_7_december():
    rig = Rig()
    ran = rig.press('KCTRL_REWIND')
    assert ran[:5] == ['SAVE_GCODE_STATE NAME=kctrl_buttons', 'G28 X Y', 'BED_MESH_CLEAR', 'M400',
                       'M109 S220']
    assert ran[5:16] == HOT
    assert ran[16:] == ['TURN_OFF_HEATERS', 'G90', 'G1 Y273 F6000', 'M400',
                        'RESTORE_GCODE_STATE NAME=kctrl_buttons MOVE=0', 'TURN_OFF_HEATERS']
    assert rig.said[-1] == 'K1 Control: T1B rembobine, tete vide, chauffes coupees'
    assert rig.booked == [] and rig.module.proof is None


def test_a_head_in_the_bin_leaves_by_y_before_anything_else():
    rig = Rig(axes='xyz', position=(200., 305., 20., 0.))
    ran = rig.press('KCTRL_REWIND')
    assert ran[1:7] == ['BED_MESH_CLEAR', 'G90', 'G1 Y273 F6000', 'M400', 'G1 Z35 F600', 'M400']
    assert not any(line.startswith('G28') for line in ran)


def test_homing_comes_before_the_mesh_is_cleared():
    # The stock homing loads the default mesh again.
    ran = Rig(axes='z').press('KCTRL_REWIND')
    assert ran.index('G28 X Y') < ran.index('BED_MESH_CLEAR') < ran.index('M109 S220')


def test_another_material_is_pulled_hotter():
    assert 'M109 S240' in Rig(material='000003').press('KCTRL_REWIND')
    assert 'M109 S240' in Rig(material='-1').press('KCTRL_REWIND')


def test_a_live_route_is_closed_like_the_stock_unload():
    rig = Rig(route='T1B')
    rig.press('KCTRL_REWIND')
    assert rig.booked == [('T1B', None)]


def test_from_the_tube_nothing_heats_or_moves():
    for name in ('KCTRL_REWIND', 'KCTRL_UNBLOCK'):
        rig = Rig(head=False)
        rig.press(name)
        assert REWIND in rig.ran and rig.said[-1] == 'K1 Control: T1B rembobine, tube vide'
        assert not any(line.startswith(('M10', 'G28', 'G1', 'BOX_CUT')) for line in rig.ran)


@pytest.mark.parametrize('phase', ['failed', 'idle'])
@pytest.mark.parametrize('name', ['KCTRL_REWIND', 'KCTRL_UNBLOCK'])
def test_what_a_failed_end_left_in_the_tube_is_taken_back(name, phase):
    # 8 December 2026, 16:50: key849, head empty, route still engaged.
    rig = Rig(head=False, route='T1B', phase=phase, state='complete')
    rig.press(name)
    assert rig.said[-1] == 'K1 Control: T1B rembobine, tube vide'
    assert rig.booked == [('T1B', None)] and rig.end.clearer.asked is None


@pytest.mark.parametrize('kw', [{'state': 'printing'}, {'state': 'paused'}, {'paused': True},
                                {'active': True}, {'phase': 'rewinding'}, {'inflight': True},
                                {'state': None}])
@pytest.mark.parametrize('name', ['KCTRL_REWIND', 'KCTRL_UNBLOCK'])
def test_never_in_a_print(name, kw):
    rig = Rig(**kw)
    assert rig.press(name) == [] and 'en cours' in rig.said[-1]


@pytest.mark.parametrize('kw', [{'tubes': 0}, {'tubes': 0, 'head': False}, {'tubes': 6},
                                {'tubes': None}, {'route': 'T1C'}])
def test_an_unclear_filament_is_refused_before_any_effect(kw):
    rig = Rig(**kw)
    assert rig.press('KCTRL_REWIND') == [] and 'rien fait' in rig.said[-1]


def test_a_missing_end_module_is_refused():
    rig = Rig()
    del rig.objects['kctrl_end']
    assert rig.press('KCTRL_REWIND') == [] and 'rien fait' in rig.said[-1]


def test_a_blind_slot_is_woken_before_heating():
    rig = Rig(slots=0xC)
    rig.press('KCTRL_REWIND')
    assert rig.ran[1] == 'BOX_RETRUDE_PROCESS ADDR=1 NUM=0 TRIGGER=BUFFER'
    assert rig.said[-1].endswith('chauffes coupees')


PULL_B = 'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=1 ACTION=RETRUDE'


def test_a_blind_slot_is_cut_then_pulled_awake():
    # 15 December 2026: the slack pulls fail, the cut goes on, pulls wake it.
    rig = Rig(slots=0xC, wakes=4)
    rig.press('KCTRL_REWIND')
    ran = rig.ran
    assert ran.index('BOX_CUT_MATERIAL') < ran.index('G1 E-20 F5000') < ran.index(PULL_B)
    assert ran.index(PULL_B) < ran.index(REWIND) and ran.count(PULL_B) == 1
    assert ran.count('G1 E-20 F5000') == 1 and ran.count('G1 E-15 F120') == 2
    assert rig.said[-1] == 'K1 Control: T1B rembobine, tete vide, chauffes coupees'


def test_a_dead_slot_is_cut_and_left_cold():
    rig = Rig(slots=0xC, wakes=999)
    rig.press('KCTRL_REWIND')
    assert 'BOX_CUT_MATERIAL' in rig.ran and REWIND not in rig.ran
    assert rig.ran.count(PULL_B) == BUT.PULLS * BUT.ROUNDS
    assert rig.ran[-1] == 'TURN_OFF_HEATERS' and 'DEBLOQUER' in rig.said[-1]


@pytest.mark.parametrize('cut', [(), CUT[:2], ('!! can not cut material',) + CUT])
def test_no_pull_without_a_proven_cut(cut):
    rig = Rig(cut=cut)
    rig.press('KCTRL_REWIND')
    assert 'G1 E-20 F5000' not in rig.ran and rig.ran[-1] == 'TURN_OFF_HEATERS'


@pytest.mark.parametrize('boom', ['G28 X Y', 'M109 S220', 'BOX_CUT_MATERIAL', 'G1 E-20 F5000', REWIND])
def test_any_failure_ends_cold(boom):
    rig = Rig(boom=boom)
    with pytest.raises(RuntimeError):
        rig.press('KCTRL_REWIND')
    assert rig.ran[-1] == 'TURN_OFF_HEATERS' and rig.module.proof is None


def test_an_incomplete_rewind_is_told():
    rig = Rig(works=False, route='T1B')
    rig.press('KCTRL_REWIND')
    assert 'pas revenu en entier' in rig.said[-1] and rig.booked == []


def test_unblock_resets_the_automatic_attempts():
    rig = Rig(tubes=0, head=False)
    rig.end.clearer.tries['T1B'] = [0., 0., 0.]
    ran = rig.press('KCTRL_UNBLOCK')
    assert rig.end.clearer.tries == {} and ran[0] == 'BOX_ERROR_CLEAR' and len(ran) == 5
    assert rig.said == ['K1 Control: CFS debloque, tubes vides']


def test_unblock_leaves_a_loaded_head_alone():
    rig = Rig()
    rig.press('KCTRL_UNBLOCK')
    assert REWIND not in rig.ran and 'REMBOBINER' in rig.said[-1]


def test_every_tube_and_every_message_fits_the_console():
    rig = Rig(tubes=6, head=False)
    rig.press('KCTRL_UNBLOCK')
    assert 'plusieurs tubes' in rig.said[-1]


def test_the_buttons_exist_as_macros():
    text = (ROOT / 'cfs-buttons-v1/k1-control-buttons-v1.cfg').read_text(encoding='ascii')
    for line in ('[kctrl_buttons]', '[gcode_macro REMBOBINER]', '[gcode_macro DEBLOQUER]',
                 '  KCTRL_REWIND', '  KCTRL_UNBLOCK'):
        assert line in text.splitlines()
