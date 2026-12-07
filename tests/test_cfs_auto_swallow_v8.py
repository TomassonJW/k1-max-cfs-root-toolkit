"""ADR-084: at rest, an inserted filament is swallowed without any command."""
import importlib.util
from contextlib import nullcontext
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


END = load('end_v8', ROOT / 'packages/k1-control-v1/cfs-auto-swallow-v8/kctrl_end.py')
v7 = load('v7_replay_for_v8', Path(__file__).with_name('test_cfs_slot_sensor_optional_v7.py'))
v7.END = v7.v6.END = END
for _name in dir(v7):
    if _name.startswith('test_'):
        globals()[_name] = getattr(v7, _name)
successor, v6_fixture = v7.successor, v7.v6_fixture

RUN_B = 'BOX_SET_PRE_LOADING ADDR=1 NUM=2 ACTION=RUN'


def frame(*slots, status=0x30, addr=1):
    body = [7, status, 0x0A, *slots]
    return bytes([0xF7, addr] + body + [END.crc8(body)])


IN, OUT = frame(0, 1, 0, 0), frame(0, 2, 0, 0)


def test_recorded_frames_match_the_builder():
    assert IN.hex() == 'f707300a0001000000'.replace('f707', 'f70107')
    assert OUT.hex() == 'f70107300a00020000bd'


def rest(slots=0xE, tubes=0, head=False, route='None', state='standby', active=False, spin=34.):
    end = v7.printing(v7.Bus(slots, tubes), route=route, head=head, state=state, active=active)
    clock = SimpleNamespace(now=100.)
    end.calls, end.said, end.ran = [], [], []
    end.reactor = SimpleNamespace(monotonic=lambda: clock.now,
                                  register_callback=lambda cb, t: end.calls.append((t, cb)))

    def script(text):
        end.ran.append(text)
        clock.now += spin
    end.gcode = SimpleNamespace(get_mutex=nullcontext, run_script_from_command=script,
                                respond_info=end.said.append)
    end.phase, end.clock = 'idle', clock
    end.swallow = END.Swallow(end)
    return end


def send(end, *frames):
    for wait, raw in frames:
        end.clock.now += wait
        end.filter_answer(raw)
    while end.calls:
        t, cb = end.calls.pop(0)
        end.clock.now = max(end.clock.now, t)
        cb(t)


def test_insertion_is_swallowed_once():
    end = rest()
    send(end, (0, OUT), (30, IN), (4, IN))
    assert end.ran == [RUN_B] and end.said == ['K1 Control: T1B avale']


def test_first_insertion_after_a_restart():
    end = rest()
    send(end, (0, IN))
    assert end.ran == [RUN_B]


def test_second_cfs_and_slot_mask():
    end = rest()
    send(end, (0, frame(0, 0, 0, 1, addr=2)))
    assert end.ran == ['BOX_SET_PRE_LOADING ADDR=2 NUM=8 ACTION=RUN']


def test_a_quick_hand_is_served():
    # Slot D, 17:15:59 to 17:16:04 on 7 December 2026: refused by the first V8.
    end = rest()
    send(end, (0, frame(0, 0, 0, 2)), (4.5, frame(0, 0, 0, 1)))
    assert end.ran == ['BOX_SET_PRE_LOADING ADDR=1 NUM=8 ACTION=RUN']


def test_a_retry_is_served_at_once():
    end = rest()
    send(end, (0, IN))
    send(end, (5, OUT), (9, IN))
    assert end.ran == [RUN_B, RUN_B]


def test_the_condemned_slot_never_runs():
    end = rest(slots=0xF)
    send(end, (0, frame(1, 0, 0, 0)))
    assert end.ran == []
    send(end, (0, frame(1, 0, 0, 0, addr=2)))
    assert end.ran == ['BOX_SET_PRE_LOADING ADDR=2 NUM=1 ACTION=RUN']


def test_removed_again_before_the_delay():
    end = rest()
    send(end, (0, IN), (3, OUT))
    assert end.ran == [] and end.said == []


def test_a_board_that_preloads_itself_is_left_alone():
    end = rest()
    send(end, (0, IN), (4, frame(0x14, 0x22, 2, 0, status=0)))
    assert end.ran == []


def test_a_flickering_sensor_is_bounded_and_told():
    end = rest()
    for _ in range(6):
        send(end, (4, OUT), (4, IN))
    assert end.ran == [RUN_B] * 4
    assert end.said[-1] == 'K1 Control: T1B insere, pas avale (4 essais en 10 min, capteur suspect)'
    send(end, (600, OUT), (4, IN))
    assert end.ran == [RUN_B] * 5


def test_a_board_that_did_not_turn_says_so():
    end = rest(spin=.1)
    send(end, (0, IN))
    assert end.said == ['K1 Control: T1B insere, le CFS n a pas tourne']


@pytest.mark.parametrize('kw', [
    {'state': 'printing', 'active': True}, {'state': 'paused'}, {'active': True},
    {'head': True}, {'head': None}, {'route': 'C'}, {'tubes': 4}, {'tubes': None},
    {'slots': 0xC}, {'slots': None}])
def test_never_at_the_wrong_time(kw):
    end = rest(**kw)
    send(end, (0, IN))
    assert end.ran == [] and end.swallow.pending == {}


@pytest.mark.parametrize('change', [{'phase': 'rewinding'}, {'inflight': True}])
def test_never_during_an_owned_end(change):
    end = rest()
    vars(end).update(change)
    send(end, (0, IN))
    assert end.ran == []


def test_a_command_error_is_contained():
    end = rest()

    def boom(text):
        raise RuntimeError('key171')
    end.gcode.run_script_from_command = boom
    send(end, (0, IN))
    assert 'key171' in end.swallow.last and end.swallow.pending == {}


@pytest.mark.parametrize('raw', [b'', IN[:-1], IN[:-1] + bytes([9]), frame(0, 3, 0, 0)])
def test_other_frames_do_nothing(raw):
    end = rest()
    send(end, (0, raw))
    assert end.ran == []
