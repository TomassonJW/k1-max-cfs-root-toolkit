"""ADR-085: a flickering CFS slot sensor spoils neither the end nor the relay."""
import importlib.util
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


END = load('end_v9', ROOT / 'packages/k1-control-v1/cfs-unstable-slot-v9/kctrl_end.py')
v8 = load('v8_replay_for_v9', Path(__file__).with_name('test_cfs_auto_swallow_v8.py'))
v7 = v8.v7
v8.END = v7.END = v7.v6.END = END
for _name in dir(v8):
    if _name.startswith('test_'):
        globals()[_name] = getattr(v8, _name)
successor, v6_fixture = v8.successor, v8.v6_fixture
v5 = v7.v5
for _name in ('test_end_on_a_slot_read_empty_keeps_the_filament_uncut',
              'test_end_rewinds_when_the_slot_is_seen_or_unknown',
              'test_one_present_read_is_enough_to_rewind',
              'test_a_flickering_sensor_is_bounded_and_told'):
    del globals()[_name]


ERR4 = bytes([0xF7, 1, 3, 0x16, 0x11, 0xE3])   # recorded 18 September 2026, 19:50:12
ASIDE = [([None, None, 17.42, None], 10.), ([210., 273., None, None], 150.)]
RELEASE = ([None, 291.5, None, None], 30.)


def job(slots, refusals=0):
    """slots: mask, or function of the fake clock."""
    p, c = v5.refill_on()
    bus = v7.Bus()
    send = bus.cmd_send_data_with_response

    def ask(*args):
        bus.masks[0] = slots(p) if callable(slots) else slots
        return send(*args)
    bus.cmd_send_data_with_response = ask
    p.obj['serial_485 serial485'] = bus
    action = p.obj['box'].box_action
    stock, action.refused = action.communication_retrude_process, 0

    def retrude(*args):
        if action.refused < refusals:
            action.refused += 1
            p.gcode.scripts.append('REFUSED')
            return c.filter_answer(ERR4)[3] == 0
        return stock(*args)
    action.communication_retrude_process = retrude
    return p, c


def test_recorded_refusal_has_a_valid_crc():
    assert END.crc8(ERR4[2:-1]) == ERR4[-1]


@pytest.mark.parametrize('slots', [0xE, 2, None, RuntimeError()])
def test_a_seen_or_unreadable_slot_ends_as_before(slots):
    p, c = job(slots)
    v5.base.finish(p, c)
    assert c.phase == 'complete' and p.gcode.scripts.count(v5.REWIND) == 1
    assert p.obj['toolhead'].moves == [RELEASE]


@pytest.mark.parametrize('back', [4., 60., 110.])
def test_the_end_waits_off_the_part_then_rewinds(back):
    p, c = job(lambda p: 0xE if p.reactor.now >= back else 0xC)
    v5.base.finish(p, c)
    assert c.phase == 'complete' and not c.failure
    assert p.gcode.scripts.count(v5.REWIND) == 1 and c.get_status()['retained'] is False
    assert p.obj['toolhead'].moves == ASIDE + [RELEASE]


def test_a_slot_that_never_comes_back_keeps_the_filament_uncut():
    p, c = job(0xC)
    v5.base.finish(p, c)
    assert c.phase == 'complete' and not c.failure and not p.shutdowns
    assert 'BOX_CUT_MATERIAL' not in p.gcode.scripts and v5.REWIND not in p.gcode.scripts
    assert 'T1B garde en tete' in p.gcode.messages[-1]
    assert p.obj['extruder'].status['target'] == 0 and v5.v4.gate_released(c)
    assert p.obj['box'].status['auto_refill'] == 1


def test_lost_for_good_after_the_cut_keeps_the_filament():
    p, c = job(lambda p: 0xC if 'BOX_CUT_MATERIAL' in p.gcode.scripts else 0xE)
    v5.base.finish(p, c)
    assert c.phase == 'complete' and not c.failure and v5.REWIND not in p.gcode.scripts
    assert 'G1 E-20 F5000' not in p.gcode.scripts and c.get_status()['retained'] is True
    assert p.obj['extruder'].status['target'] == 0 and v5.v4.gate_released(c)


@pytest.mark.parametrize('refusals', [1, 3])
def test_a_refused_rewind_is_asked_again(refusals):
    p, c = job(0xE, refusals)
    v5.base.finish(p, c)
    assert c.phase == 'complete' and not c.failure
    scripts = p.gcode.scripts
    assert scripts.count('REFUSED') == refusals and scripts.count(v5.REWIND) == 1
    assert scripts.count('G1 E-20 F5000') == 1 and scripts.count('G1 E-15 F120') == refusals + 1
    assert c.get_status()['rewinds_retried'] == refusals


def test_endless_refusals_fail_cold_and_never_finalize():
    p, c = job(0xE, 99)
    v5.base.finish(p, c)
    assert c.phase == 'failed' and c.failure == 'rewind_refused_by_cfs'
    assert p.gcode.scripts.count('REFUSED') == 4 and 'END_PRINT_NO_M84' not in p.gcode.scripts
    assert p.obj['extruder'].status['target'] == 0


@pytest.mark.parametrize('raw', [ERR4[:-1] + b'\0', bytes([0xF7, 2]) + ERR4[2:], b'\xf7\x01\x03\x00\x11\xca'])
def test_no_other_answer_is_turned_into_a_success(raw):
    p, c = job(0xE)
    c.phase, c.run = 'rewinding', {'route': 'T1B', 'deadline': None}
    assert c.filter_answer(raw) is raw and c.rewind_refused is False
    c.phase = 'cutting'
    assert c.filter_answer(ERR4) is ERR4


def relay(head=False, route='B', wait=1.):
    end = v7.printing(v7.Bus(), route=route, head=head, state='paused', active=False, path='a.gcode')
    clock = SimpleNamespace(now=50.)
    end.reactor = SimpleNamespace(monotonic=lambda: clock.now)
    end.refill = lambda gcmd: 'stock'
    assert end.cmd_refill(None) == 'stock'
    clock.now += wait
    return end


def test_the_spent_slot_is_never_its_own_replacement():
    assert relay().filter_answer(v7.answer(1, 0xE)) == v7.answer(1, 0xC)


@pytest.mark.parametrize('kw,raw', [
    ({'head': True}, v7.answer(1, 0xE)), ({'route': 'None'}, v7.answer(1, 0xE)),
    ({'wait': 16.}, v7.answer(1, 0xE)), ({}, v7.answer(2, 0xE)), ({}, v7.answer(1, 0xC))])
def test_every_other_sensor_read_is_untouched(kw, raw):
    assert relay(**kw).filter_answer(raw) is raw


def test_real_runout_still_reaches_the_stock_module():
    end = v7.printing(v7.Bus(tubes=0))
    assert end.filter_answer(v7.FALSE) is v7.FALSE


def test_flicker_in_a_print_is_silent_and_later_swallows_nothing():
    # 7 December 2026, 17:31 to 17:38: slot B, engaged and printing.
    end = v8.rest(state='printing', active=True, head=True, route='B')
    for _ in range(20):
        v8.send(end, (4, v8.OUT), (4, v8.IN))
    assert end.said == [] and end.ran == []
    after = v8.rest()
    after.swallow.seen = {'T1B': [after.clock.now] * 6}
    for _ in range(3):
        v8.send(after, (4, v8.OUT), (4, v8.IN))
    assert after.ran == []
    assert after.said == ['K1 Control: capteur de T1B instable, avalement automatique suspendu']
    v8.send(after, (700, v8.OUT), (4, v8.IN))
    assert after.ran == [v8.RUN_B]
