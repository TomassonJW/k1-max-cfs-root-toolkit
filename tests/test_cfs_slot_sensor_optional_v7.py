"""ADR-083: a CFS slot sensor alone neither pauses a print nor fails an end.

Replays the V6 suite (and through it V5) on V7, then the new rules.
"""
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


END = load('end_v7', ROOT / 'packages/k1-control-v1/cfs-slot-sensor-optional-v7/kctrl_end.py')
v6 = load('v6_replay_for_v7', Path(__file__).with_name('test_end_false_runout_v6.py'))
v6.END = END
for _name in dir(v6):
    if _name.startswith('test_'):
        globals()[_name] = getattr(v6, _name)
successor, v6_fixture = v6.successor, v6.v6
v5 = v6.v5
FALSE = v6.FALSE


def answer(addr, value):
    body = [4, 0, 8, value]
    return bytes([0xF7, addr] + body + [END.crc8(body)])


def test_recorded_frame_matches_the_builder():
    assert answer(1, 2) == b'\xf7\x01\x04\x00\x08\x02\xfe'


class Bus:
    kctrl_filter = None

    def __init__(self, slots=0xC, tubes=2):
        self.masks, self.asked = {0: slots, 1: tubes}, []

    def cmd_send_data_with_response(self, frame, timeout, retry):
        self.asked.append(bytes(frame))
        value = self.masks[frame[4]]
        if isinstance(value, Exception):
            raise value
        return answer(frame[0], value) if type(value) is int else value


def printing(bus, route='B', head=True, **kw):
    end = v6.printer(**dict({'state': 'printing', 'active': True}, **kw))
    unit = {'state': 'connect', 'filament': 'None'}
    objects = {'serial_485 serial485': bus,
               'box': {'enable': 1, 'state': 'connect', 'T1': dict(unit, filament=route), 'T2': unit},
               'filament_switch_sensor filament_sensor_2': {'filament_detected': head}}
    base = end.printer.lookup_object

    def lookup(name, default=None):
        value = objects.get(name)
        if value is None:
            return base(name) if name not in objects else default
        return value if name.startswith('serial') else SimpleNamespace(get_status=lambda t: value)
    end.printer = SimpleNamespace(lookup_object=lookup)
    end.boxes = 2
    return end


@pytest.mark.parametrize('kw', [{}, {'state': 'paused', 'active': False, 'path': 'a.gcode'}])
def test_print_ignores_the_slot_when_head_and_tube_see_filament(kw):
    bus = Bus()
    end = printing(bus, **kw)
    assert end.filter_answer(FALSE)[3] == 0 and end.masked == 1
    assert bus.asked == [b'\x01\x04\xff\x08\x01']


@pytest.mark.parametrize('kw', [
    {'bus': Bus(tubes=0)}, {'bus': Bus(tubes=1)}, {'bus': Bus(tubes=None)},
    {'bus': Bus(tubes=RuntimeError())}, {'bus': Bus(tubes=b'\xf7\x01\x04\x00\x08\x02\x00')},
    {'bus': None}, {'bus': Bus(), 'head': False}, {'bus': Bus(), 'route': 'None'},
    {'bus': Bus(), 'route': '?'}])
def test_any_doubt_leaves_the_real_runout_to_the_stock(kw):
    assert printing(**kw).filter_answer(FALSE) is FALSE


def test_a_report_of_the_other_cfs_is_left_alone():
    body = [7, 0x50, 0x0A, 0x14, 0x24, 0, 2]
    frame = bytes([0xF7, 2] + body + [END.crc8(body)])
    bus = Bus()
    assert printing(bus).filter_answer(frame) is frame and bus.asked == []


@pytest.mark.parametrize('tubes,calls', [(2, 0), (0, 1)])
def test_flush_in_a_print_only_after_a_real_runout(tubes, calls):
    end, ran = printing(Bus(tubes=tubes)), []
    end.flush = ran.append
    end.cmd_flush(SimpleNamespace(respond_info=lambda m: None))
    assert len(ran) == calls


def test_no_query_outside_the_main_thread():
    import threading
    bus, out = Bus(), []
    end = printing(bus)
    thread = threading.Thread(target=lambda: out.append(end.filter_answer(FALSE)))
    thread.start()
    thread.join()
    assert out[0] is FALSE and bus.asked == []


def ended(slots):
    p, c = v5.refill_on()
    p.obj['serial_485 serial485'] = bus = Bus(slots=slots)
    v5.base.finish(p, c)
    return p, c, bus


def test_end_on_a_slot_read_empty_keeps_the_filament_uncut():
    p, c, bus = ended(0xC)
    assert c.phase == 'complete' and not c.failure and c.inflight is False
    assert bus.asked == [bytes((1, 4, 255, 8, 0))] * 3
    off, on = v5.REFILL % 0, v5.REFILL % 1
    assert p.gcode.scripts == [off, *END.RETAINED_FINISH, 'M84', on]
    assert c.get_status()['retained'] is True and c.get_status()['slot'] == 'T1B'
    assert p.obj['extruder'].status['target'] == 0 and p.obj['box'].status['T1']['filament'] == 'B'
    assert 'T1B garde en tete' in p.gcode.messages[-1]
    assert not p.logical_updates and v5.v4.gate_released(c)


@pytest.mark.parametrize('slots', [0xE, 2, None, RuntimeError()])
def test_end_rewinds_when_the_slot_is_seen_or_unknown(slots):
    p, c, bus = ended(slots)
    assert c.phase == 'complete' and p.gcode.scripts.count(v5.REWIND) == 1
    assert len(bus.asked) == 1 and c.get_status()['retained'] is False


def test_one_present_read_is_enough_to_rewind():
    p, c = v5.refill_on()
    p.obj['serial_485 serial485'] = bus = Bus()
    send = bus.cmd_send_data_with_response

    def flaky(*args):
        bus.masks[0] = 0xE if len(bus.asked) == 2 else 0xC
        return send(*args)
    bus.cmd_send_data_with_response = flaky
    v5.base.finish(p, c)
    assert c.phase == 'complete' and p.gcode.scripts.count(v5.REWIND) == 1


def test_sensor_command_reads_both_masks():
    end, said = printing(Bus()), []
    end.cmd_sensors(SimpleNamespace(respond_info=said.append))
    assert said == ['K1 Control: CFS 1, cases CD, tubes B', 'K1 Control: CFS 2, cases CD, tubes B']
