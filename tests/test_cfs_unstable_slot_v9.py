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
              'test_a_flickering_sensor_is_bounded_and_told',
              'test_the_condemned_slot_never_runs'):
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


# 15 December 2026, Thomas: a blind slot never keeps the filament in the head.
PULL_B = 'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=1 ACTION=RETRUDE'
STOP_B = 'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=1 ACTION=STOP'


def test_a_blind_slot_is_cut_then_pulled_awake():
    p, c = job(lambda p: 0xE if PULL_B in p.gcode.scripts else 0xC)
    v5.base.finish(p, c)
    s = p.gcode.scripts
    assert c.phase == 'complete' and not c.failure and not p.shutdowns
    assert s.index('BOX_CUT_MATERIAL') < s.index('G1 E-20 F5000') < s.index(PULL_B) < s.index(v5.REWIND)
    assert s.count(PULL_B) == 1 and s.index(STOP_B) > s.index(PULL_B) and s.count('G1 E-20 F5000') == 1
    assert s.count('G1 E-15 F120') == 2 and c.get_status()['slots_woken'] == 1
    assert c.get_status()['retained'] is False and 'tete vide' in p.gcode.messages[-1]
    assert p.obj['extruder'].status['target'] == 0 and v5.v4.gate_released(c)


def test_lost_after_the_cut_is_pulled_awake_too():
    def slots(p):
        s = p.gcode.scripts
        return 0xE if 'BOX_CUT_MATERIAL' not in s or PULL_B in s else 0xC
    p, c = job(slots)
    v5.base.finish(p, c)
    assert c.phase == 'complete' and not c.failure and p.gcode.scripts.count(v5.REWIND) == 1


def test_a_slot_that_never_wakes_fails_hot_free_and_cut():
    p, c = job(0xC)
    v5.base.finish(p, c)
    s = p.gcode.scripts
    assert c.phase == 'failed' and 'slot_sensor_empty' in c.failure and not p.shutdowns
    assert 'BOX_CUT_MATERIAL' in s and v5.REWIND not in s
    assert s.count(PULL_B) == s.count(STOP_B) == END.WAKE_ROUNDS * END.WAKE_PULLS
    assert p.obj['extruder'].status['target'] == 0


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


# Colour changes: the two bus commands the board refuses on an empty slot.
REWIND_B, LOAD_D = b'\x01\x05\xff\x11\x02\x01', b'\x01\x06\xff\x10\x08\x00\x00'
OK = b'\xf7\x01\x03\x00\x11\xca'


class Line(v7.Bus):
    """The patched serial layer, the slot answers coming from a script."""
    kctrl_exchange = None

    def __init__(self, clock, slots, answers=()):
        super().__init__()
        self.clock, self.slots, self.answers, self.sent = clock, slots, list(answers), []

    def send(self, frame, *args):
        if frame[3] == 8:
            self.masks[0] = self.slots(self.clock.now) if callable(self.slots) else self.slots
            return super().cmd_send_data_with_response(frame, *args)
        self.sent.append((self.clock.now, bytes(frame)))
        return self.answers.pop(0) if self.answers else OK

    def cmd_send_data_with_response(self, *args):
        return self.kctrl_exchange(self.send, args, {}) if self.kctrl_exchange else self.send(*args)


def change(slots, answers=(), hot=True, **kw):
    clock = SimpleNamespace(now=0.)
    bus = Line(clock, slots, answers)
    end = v7.printing(bus, **kw)
    end.removed, end.calm, end.present = set(), {}, {}
    end.reactor = SimpleNamespace(monotonic=lambda: clock.now,
                                  pause=lambda t: setattr(clock, 'now', t))
    base, moves = end.printer.lookup_object, []
    extra = {'toolhead': SimpleNamespace(get_position=lambda: [1., 2., 3., 100.],
                                         manual_move=lambda p, v: moves.append((p, v))),
             'extruder': SimpleNamespace(get_status=lambda t: {
                 'can_extrude': hot, 'target': 195. if hot else 0., 'temperature': 195. if hot else 20.}),
             'pause_resume': SimpleNamespace(get_status=lambda t: {'is_paused': False})}
    end.printer = SimpleNamespace(is_shutdown=lambda: False,
                                  lookup_object=lambda n, d=None: extra.get(n) or base(n, d))
    bus.kctrl_exchange = end.exchange
    return end, bus, moves, clock


@pytest.mark.parametrize('request_', [REWIND_B, LOAD_D])
def test_a_present_slot_costs_nothing(request_):
    end, bus, moves, clock = change(0xE)
    assert bus.cmd_send_data_with_response(request_, 150) is OK
    assert bus.sent == [(0., request_)] and moves == [] and end.slot_waits == 0


def test_a_rewind_waits_for_the_flicker_with_its_pull():
    end, bus, moves, clock = change(lambda now: 0xE if now >= 45 else 0xC)
    bus.cmd_send_data_with_response(REWIND_B, 150)
    assert len(bus.sent) == 1 and 45 <= bus.sent[0][0] < 46
    assert moves == [([None, None, None, 85.], 2.)] and end.slot_waits == 1


def test_a_cold_wait_never_pulls():
    end, bus, moves, clock = change(lambda now: 0xE if now >= 45 else 0xC, hot=False)
    bus.cmd_send_data_with_response(REWIND_B, 150)
    assert len(bus.sent) == 1 and moves == []


def test_a_load_waits_without_any_move():
    end, bus, moves, clock = change(lambda now: 0xF if now >= 20 else 7)
    bus.cmd_send_data_with_response(LOAD_D, 90)
    assert 20 <= bus.sent[0][0] < 21 and moves == []


def test_a_refusal_slipping_through_is_asked_again():
    end, bus, moves, clock = change(0xE, [ERR4, ERR4, OK])
    assert bus.cmd_send_data_with_response(REWIND_B, 150) is OK and len(bus.sent) == 3


def test_a_dead_slot_goes_to_the_stock_after_five_minutes():
    end, bus, moves, clock = change(0xC, [ERR4])
    bus.cmd_send_data_with_response(REWIND_B, 150)
    assert len(bus.sent) == 1 and 300 <= bus.sent[0][0] < 301


def test_the_owned_end_keeps_its_own_waits():
    end, bus, moves, clock = change(0xC, [ERR4])
    end.inflight = True
    assert bus.cmd_send_data_with_response(REWIND_B, 150) is ERR4 and bus.sent[0][0] == 0.


@pytest.mark.parametrize('raw', [b'\x01\x03\xff\x0a', b'\x01\x05\xff\x04\x02\x00',
                                 b'\x01\x06\xff\x10\x08\x05\x00', b'\xfe\x05\x00\xa1\xfe\xfe', b''])
def test_other_questions_pass_straight(raw):
    end, bus, moves, clock = change(0)
    if raw:
        bus.cmd_send_data_with_response(raw, 1)
        assert bus.sent == [(0., raw)] and bus.asked == []


def test_a_failing_transport_is_raised_once():
    end, bus, moves, clock = change(0xE)

    def dead(*args):
        raise RuntimeError('bus')
    with pytest.raises(RuntimeError):
        end.exchange(dead, (b'\x01\x03\xff\x0a',), {})


SLOTS, TUBES = b'\x01\x04\xff\x08\x00', b'\x01\x04\xff\x08\x01'


def test_the_stock_view_of_slots_is_steady_but_tubes_and_our_reads_are_not():
    end, bus, moves, clock = change(lambda now: 0xE if now < 1 else 0x2)
    assert bus.cmd_send_data_with_response(SLOTS, 1, False)[5] == 0xE
    clock.now = 2.
    seen = bus.cmd_send_data_with_response(SLOTS, 1, False)
    assert seen == v7.answer(1, 0xE)
    assert end._sensor_mask(1, 0) == 2 and bus.cmd_send_data_with_response(TUBES, 1, False)[5] == 2
    # The relay: the spent slot B is dropped, C stays offered.
    end2, bus2, _, clock2 = change(0xE, head=False)
    bus2.cmd_send_data_with_response(SLOTS, 1, False)
    end2.refill_until = 10.
    assert bus2.cmd_send_data_with_response(SLOTS, 1, False)[5] == 0xC


def test_idle_slots_do_not_vanish_during_a_print_and_are_told_after():
    end, bus, moves, clock = change(0xE)
    calm = v8.frame(0x15, 0x23, 0, 2, status=0)
    end.filter_answer(calm)
    assert end.filter_answer(v8.frame(0, 0, 2, 0)) == calm            # C flickers out
    assert end.filter_answer(v8.frame(0, 0, 1, 0)) == calm            # and back
    out_b = v8.frame(0, 2, 0, 0)
    assert end.filter_answer(out_b) is out_b                          # engaged slot: the truth
    both = end.filter_answer(v8.frame(0, 2, 0, 2))
    assert both == v8.frame(0, 2, 0, 0) and end.removed == {'T1D'}
    assert end.filter_answer(calm) is calm
    end.printing = lambda: False
    assert end.filter_answer(calm) == v8.frame(0, 0, 0, 2) and end.removed == set()
    assert end.filter_answer(calm) is calm


def test_a_false_alarm_inside_a_colour_change_is_masked():
    end, bus, moves, clock = change(0xC, head=False)
    assert end.filter_answer(v7.FALSE)[3] == 0


def test_a_paused_empty_head_still_reaches_the_relay():
    end, bus, moves, clock = change(0xC, head=False, state='paused', active=False, path='a.gcode')
    assert end.filter_answer(v7.FALSE) is v7.FALSE


def test_the_serial_layer_offers_both_hooks():
    text = (ROOT / 'packages/k1-control-v1/cfs-unstable-slot-v9/serial_485.py').read_text(encoding='utf-8')
    assert 'return self.kctrl_exchange(self.kctrl_send, args, kwargs)' in text
    assert 'response = self.kctrl_filter(response)' in text
    compile(text, 'serial_485.py', 'exec')


# 8 December 2026, 10:30: B left in the tube by the board's own preload.
ERR5 = bytes([0xF7, 1, 7, 0x17, 0x0A, 0x15, 0x23, 0, 4, 0x44])


def stuck_tube(slots=0xC, wakes=1, clears=True, tubes=2, **kw):
    """B in the tube; its slot sensor comes back after `wakes` pulls."""
    end = v8.rest(slots=slots, tubes=tubes, **kw)
    masks = {0: slots, 1: tubes}
    end.pulls, end.clearer = 0, END.ClearTube(end)
    end._sensor_mask = lambda addr, pos: masks[pos] if addr == 1 else (0xF if pos == 0 else 0)
    end.reactor.pause = lambda t: setattr(end.clock, 'now', max(end.clock.now, t))

    def script(text):
        end.ran.append(text)
        end.clock.now += 1.
        if text.endswith('ACTION=RETRUDE'):
            end.pulls += 1
            if end.pulls >= wakes:
                masks[0] |= 2
        if text.startswith('BOX_RETRUDE_PROCESS') and clears:
            masks[1] = 0
    end.gcode.run_script_from_command = script
    end.masks = masks
    return end


REWIND_STUCK = 'BOX_RETRUDE_PROCESS ADDR=1 NUM=B TRIGGER=MATERIAL'
PULL = 'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=1 ACTION=RETRUDE'
HALT = 'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=1 ACTION=STOP'


def drive(end, *frames):
    for wait, raw in frames:
        end.clock.now += wait
        end.filter_answer(raw)
    for _ in range(4):
        if not end.calls:
            break
        t, cb = end.calls.pop(0)
        end.clock.now = max(end.clock.now, t)
        cb(t)


def test_a_filament_left_in_the_tube_is_taken_back_alone():
    end = stuck_tube()
    drive(end, (0, ERR5), (4, ERR5))
    assert end.ran == ['BOX_ERROR_CLEAR', 'BOX_SET_BOX_MODE ADDR=1 MODE=IDLE NUM=0',
                       PULL, HALT, REWIND_STUCK]
    assert end.said == ['K1 Control: T1B etait reste dans le tube, rembobine']
    assert end.clearer.count == 1


def test_no_pull_when_the_slot_already_reads_present():
    end = stuck_tube(slots=0xE)
    drive(end, (0, ERR5))
    assert PULL not in end.ran and end.ran[-1] == REWIND_STUCK


def test_an_insertion_alone_is_checked_after_the_preload():
    end = stuck_tube()
    end.swallow = None
    start = end.clock.now
    drive(end, (0, v8.frame(0, 1, 0, 0)))
    assert REWIND_STUCK in end.ran and end.clock.now >= start + 45.


@pytest.mark.parametrize('kw', [{'head': True}, {'route': 'B'}, {'state': 'printing', 'active': True},
                                {'state': 'paused'}, {'tubes': 0}, {'tubes': 6}])
def test_never_touched_unless_one_tube_at_rest_with_an_empty_head(kw):
    end = stuck_tube(**kw)
    drive(end, (0, ERR5))
    assert end.ran == []


def test_a_blind_sensor_bounds_the_pulls_and_always_stops_the_motor():
    end = stuck_tube(wakes=99)
    drive(end, (0, ERR5))
    for _ in range(40):
        drive(end, (70, ERR5))
    assert REWIND_STUCK not in end.ran and end.ran.count(PULL) == 24
    assert end.ran.count(PULL) == end.ran.count(HALT)
    assert 'K1 Control: T1B reste bloque dans le tube' in end.said


def test_the_motor_stops_when_a_pull_breaks():
    end = stuck_tube()
    script = end.gcode.run_script_from_command

    def broken(text):
        script(text)
        if text == PULL:
            raise RuntimeError('bus')
    end.gcode.run_script_from_command = broken
    drive(end, (0, ERR5))
    assert end.ran[-1] == HALT and end.clearer.last.startswith('error')


def test_the_sensor_waking_up_does_not_swallow_again():
    end = stuck_tube()
    drive(end, (0, ERR5))
    end.ran.clear()
    drive(end, (1, v8.frame(0, 1, 0, 0)))
    assert not any('PRE_LOADING' in text for text in end.ran)


def test_at_rest_a_rewind_never_waits_for_the_slot():
    end = stuck_tube()
    assert end._asked_slot([1, 5, 0xFF, 0x11, 2, 1]) is None


CALM = v8.frame(0x15, 0x24, 0, 0, status=0)


def test_a_silent_board_is_noticed_too():
    # 8 December 2026, 10:53: no error, no event.
    end = stuck_tube()
    drive(end, (0, CALM))
    assert end.ran == []
    for _ in range(6):
        drive(end, (4, CALM))
    assert end.ran[-1] == REWIND_STUCK and end.clearer.count == 1


def test_a_tube_crossed_by_a_load_is_left_alone():
    end = stuck_tube()
    drive(end, (0, CALM))
    end.masks[1] = 0
    for _ in range(6):
        drive(end, (4, CALM))
    end.masks[1] = 2
    drive(end, (16, CALM))
    end.masks[1] = 0
    drive(end, (16, CALM))
    assert end.ran == []


def test_a_quiet_tube_is_not_asked_at_every_poll():
    end = stuck_tube(tubes=0)
    asked = []
    look = end.clearer.stuck
    end.clearer.stuck = lambda addr: asked.append(addr) or look(addr)
    for _ in range(30):
        drive(end, (4, CALM))
    assert 5 <= len(asked) <= 9


def test_a_busy_board_is_waited_for():
    end = stuck_tube()
    busy = v8.frame(0x15, 0x24, 2, 0, status=0)
    for _ in range(8):
        drive(end, (4, busy))
    assert end.ran == []


def lost_card(slots=0xE, vender='none', material='000001', **kw):
    end = stuck_tube(slots=slots, tubes=0, **kw)
    status, unit = end._status, {'vender': ['none', vender, 'unknown', 'unknown'],
                                 'material_type': ['-1', material, '000001', '000001'],
                                 'color_value': ['-1', '0000000', '0000000', '0ffffff']}

    def view(name):
        value = status(name)
        return dict(value, T1=dict(value['T1'], **unit)) if name == 'box' else value
    end._status = view
    return end


def test_a_slot_seen_again_goes_back_to_the_relay():
    # 8 December 2026, 11:01: B alone out of the B+C group until this.
    end = lost_card()
    drive(end, (0, CALM))
    assert end.ran == ['BOX_MODIFY_TN_DATA ADDR=1 NUM=B PART=vender DATA=unknown',
                       'BOX_UPDATE_SAME_MATERIAL_LIST']


@pytest.mark.parametrize('kw', [{'slots': 0xC}, {'vender': 'unknown'}, {'material': '-1'},
                                {'state': 'printing', 'active': True}, {'state': 'paused'}])
def test_no_card_is_made_up(kw):
    end = lost_card(**kw)
    drive(end, (0, CALM))
    assert end.ran == []


def test_slot_a_is_swallowed_again():
    end = v8.rest(slots=0xF)
    v8.send(end, (0, v8.frame(1, 0, 0, 0)))
    assert end.ran == ['BOX_SET_PRE_LOADING ADDR=1 NUM=1 ACTION=RUN']


# 8 December 2026, 16:50: key849 at the end of a good print.
ERR7 = bytes.fromhex('f701031a111f')


def test_recorded_key849_has_a_valid_crc():
    assert END.crc8(ERR7[2:-1]) == ERR7[-1]


def test_a_rewind_that_stays_in_the_tube_is_asked_again(monkeypatch):
    monkeypatch.setitem(globals(), 'ERR4', ERR7)
    p, c = job(0xE, 1)
    v5.base.finish(p, c)
    assert c.phase == 'complete' and not c.failure
    assert p.gcode.scripts.count('REFUSED') == 1 and p.gcode.scripts.count(v5.REWIND) == 1


def test_a_slipping_spool_is_asked_once_more_only_at_the_end(monkeypatch):
    monkeypatch.setitem(globals(), 'ERR4', ERR7)
    p, c = job(0xE, 9)
    v5.base.finish(p, c)
    assert c.phase == 'failed' and p.gcode.scripts.count('REFUSED') == 2
    assert v5.REWIND not in p.gcode.scripts


def test_a_slipping_spool_is_asked_once_more_only_in_a_tool_change():
    end, bus, moves, clock = change(0xE, [ERR7, ERR7, OK])
    assert bus.cmd_send_data_with_response(REWIND_B, 150) is ERR7 and len(bus.sent) == 2


def test_a_slipping_spool_is_then_left_alone_at_rest():
    end, _ = failed_end()
    end.clearer.slips = {1: 1}
    drive(end, (0, ERR7), (0, ERR5))
    assert end.ran == []
    end._route = lambda: None
    end.masks[1] = 0            # freed by hand
    end.clearer.run(1)
    assert end.clearer.slips == {}


def test_a_rewind_that_succeeds_forgets_the_slip():
    end = stuck_tube(slots=0xE)
    ok = list(ERR7)
    ok[3], ok[5] = 0, END.crc8([3, 0, 0x11])
    drive(end, (0, ERR7))
    assert end.clearer.slips == {1: 1}
    drive(end, (0, bytes(ok)))
    assert end.clearer.slips == {}


def test_one_slip_leaves_one_try_at_rest():
    end = stuck_tube(slots=0xE)
    drive(end, (0, ERR7), (0, ERR5))
    assert end.ran[-1] == REWIND_STUCK


def test_each_key849_gives_the_end_time_for_the_next():
    p, c = job(0xE)
    c.phase, c.run = 'rewinding', {'route': 'T1B', 'deadline': 100.}
    assert c.filter_answer(ERR7)[3] == 0 and c.run['deadline'] == 160. and c.rewind_refused


def test_a_key849_in_a_tool_change_pulls_and_asks_again():
    end, bus, moves, clock = change(0xE, [ERR7, OK])
    assert bus.cmd_send_data_with_response(REWIND_B, 150) is OK and len(bus.sent) == 2
    assert moves == [([None, None, None, 85.], 2.)]


def failed_end(phase='failed', route='T1B'):
    end = stuck_tube(slots=0xE, route='B')
    end.phase, end.run = phase, {'route': route}
    booked = []
    lookup = end.printer.lookup_object
    action = SimpleNamespace(box_save=SimpleNamespace(last_cmd='T2', last_cmd_tmp=None),
                                     update_filament_pos=lambda *a: booked.append(a))
    end.printer.lookup_object = lambda name, default=None: (
        SimpleNamespace(get_status=lookup(name).get_status, box_action=action) if name == 'box'
        else lookup(name, default))
    end.refills = []
    end._restore_auto_refill = lambda: end.refills.append(1)
    return end, booked


def test_a_failed_end_is_finished_alone():
    end, booked = failed_end()
    drive(end, (0, ERR5))
    assert end.ran[-1] == REWIND_STUCK and booked == [('T1B', None)] and end.refills == [1]
    assert end.said == ['K1 Control: T1B etait reste dans le tube, rembobine']


@pytest.mark.parametrize('kw', [{'phase': 'complete'}, {'route': 'T1C'}])
def test_another_route_is_never_touched(kw):
    end, booked = failed_end(**kw)
    drive(end, (0, ERR5))
    assert end.ran == [] and booked == []
