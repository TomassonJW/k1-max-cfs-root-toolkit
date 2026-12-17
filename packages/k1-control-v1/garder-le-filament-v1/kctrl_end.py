"""Rewind confirmation correction: defer the end, resolve the live slot, prove the cut.

Disabled by default; no handler is replaced and no output hook is installed
until enabled at klippy:ready. See README.md for installation and physical qualification status.
Only the end of a job begun through START_PRINT is owned. No firmware resume
flag is written, no tool is selected, and there is no retry of a filament effect.

ADR-074: a cancellation never cuts or rewinds. With filament in the head it
keeps it, finishes like the stock cancel without its BOX_* commands, and
leaves the owner released so the next start keeps the same slot.

ADR-076: the owned end switches the stock auto refill off before any cut.
On 31 October 2026 a CFS filament error (key839) during the cut launched the
stock refill flush, which kept pushing after the end had cut the heat. The
refill comes back on, proven by reads, after a complete end or at the next
start; a failed end leaves it off until then. The touchscreen sends
BOX_ENABLE_AUTO_REFILL ENABLE=1 each time it connects, so a restart also puts
it back; an end that finds it on again before an effect stops there.

ADR-082: refill off does not stop a flush either (7 December 2026). Outside a
print, a CFS state poll reporting "no filament" (0x50) reaches the stock module
as OK, and the stock flush command is refused.

ADR-083: a slot sensor alone decides nothing. While printing or paused, the
same report is also read as OK when the head holds filament and the tube sensor
(connections), asked again at that moment, still sees the engaged slot: a real
runout clears the tube. Any doubt leaves the stock handling alone. At the end,
a slot read empty makes the CFS refuse the rewind (RETRUDE_ERR4): the filament
is then kept in the head, uncut, instead of a failed end.

ADR-084: the CFS board no longer swallows an inserted filament by itself
(7 December 2026: insertion reported, preloading enabled, no motor). At rest
only, an insertion it reports runs the stock preload of that slot.

ADR-085: a slot sensor that flickers. The board refuses a rewind at once, with
no motor, when the slot reads empty at that instant: the end waits for the slot
to read present, hides that single refusal from the stock module and asks
again. A relay never sees the spent slot as its own replacement. Insertions
reported by a flickering sensor, or during a print, swallow nothing.
The same holds for every load and rewind of a colour change: exchange() stands
around each bus question, waits for the slot before the two commands the board
refuses on an empty slot, and keeps the stock view of the idle slots steady
for the length of a print.

garder-le-filament-v1 (ADR-089, document 121): with the Mainsail switch
"Garder le filament" on (kctrl_filament_keep), a normal end with filament in
the head and its CFS route resolved keeps it there: no cut, no rewind, the
same finish as an end on a slot read empty. The next start purges it; a
start on another slot cuts and loads. Its final M84 still goes through
"Garder le Z" (kctrl_z_keep).
"""

import logging
import math
import re
import threading

SLOTS = tuple('T%d%s' % (box, slot) for box in range(1, 5) for slot in 'ABCD')
ACTIVE = ('waiting', 'heating', 'cutting', 'rewinding', 'finalizing')
# Installed END_PRINT_NO_M84 (gcode_macro.cfg 864fedde...) without BOX_END,
# BOX_END_PRINT and BOX_GET_FIVE_WAY_STATE: those would empty the head or
# drop the CFS bookkeeping the next retained start relies on.
RETAINED_FINISH = ('Qmode_exit', 'EXCLUDE_OBJECT_RESET', 'PRINT_PREPARE_CLEAR', 'M220 S100',
                   'SET_VELOCITY_LIMIT ACCEL=5000 ACCEL_TO_DECEL=2500', 'TURN_OFF_HEATERS',
                   'M107 P1', 'M107 P2', 'END_PRINT_POINT', 'WAIT_TEMP_START')
# Same purge bin as kctrl_start_policy.PurgeEnvelope and the same forward exit
# as kctrl_bin_motion: Y only, constant height, before any other move.
BIN_X = (175., 220.)
BIN_EXIT_Y = 280.
BIN_MIN_Z = 30.
BIN_EXIT = ('SAVE_GCODE_STATE NAME=kctrl_end_bin_exit\nG90\nG1 Y273 F24000\nM400\n'
            'RESTORE_GCODE_STATE NAME=kctrl_end_bin_exit MOVE=0')


FLUSH = 'BOX_EXTRUSION_ALL_MATERIALS'
BITS = {'A': 1, 'B': 2, 'C': 4, 'D': 8}
SLOT_SENSORS, TUBES = 0, 1
REFILL = 'BOX_CHECK_MATERIAL_REFILL'
REFILL_WINDOW = 15.
SLOT_WAIT = 300.
# At the end a blind slot sensor no longer keeps the filament in the head
# (Thomas, 15 December 2026): a short wait, the cut, then the common motor pulls
# until the sensor wakes, as the rest-time ClearTube does.
END_SLOT_WAIT = 60.
WAKE_PULLS = 8
WAKE_ROUNDS = 4
WAKE_PAUSE = 60.
REWINDS = 4
# Rewinds that may turn the motor for nothing (key849): the first, one more.
# 8 December 2026: the spool slipped and the filament piled up in the box.
SLIPS = 2
ASIDE = (210., 273.)


def state_poll_without_runout(message):
    """A copy of a GET_BOX_STATE answer with status 0x50 made 0x00, or None.

    f7 addr length status 0a data crc; CRC-8 (0x07) from length to the last
    data byte. Any other frame, or a bad CRC, is left alone.
    """
    frame = list(message)
    if (len(frame) < 6 or any(type(b) is not int for b in frame) or frame[0] != 0xF7
            or frame[1] not in (1, 2, 3, 4) or frame[2] != len(frame) - 3
            or frame[3] != 0x50 or frame[4] != 0x0A or crc8(frame[2:-1]) != frame[-1]):
        return None
    frame[3] = 0
    frame[-1] = crc8(frame[2:-1])
    return type(message)(frame)


def crc8(data):
    crc = 0
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = ((crc << 1) ^ 0x07 if crc & 0x80 else crc << 1) & 0xFF
    return crc


class Swallow:
    """Runs the stock preload of a slot whose insertion the CFS just reported.

    State poll, status 0x30: one byte per slot, 1 inserted, 2 removed. A quick
    re-insertion counts: on 7 December 2026 a hand took 4.5 s. A flickering
    sensor is recognised by its reports: more than LIMIT per WINDOW.
    """
    DELAY = 1.5
    LIMIT = 4
    WINDOW = 600.
    # Slots never swallowed. T1A left it on 8 December 2026, sensor cleaned.
    CONDEMNED = ()

    def __init__(self, end):
        self.end = end
        self.seen, self.told, self.pending = {}, {}, {}
        self.last = ''

    def note(self, raw):
        frame = list(raw)
        if (len(frame) != 10 or any(type(b) is not int for b in frame) or frame[0] != 0xF7
                or frame[1] not in (1, 2, 3, 4) or frame[2] != 7 or frame[4] != 0x0A
                or crc8(frame[2:-1]) != frame[-1]):
            return
        now = self.end.reactor.monotonic()
        if frame[3] == 0:
            # The board is preloading this slot itself: nothing left to do.
            for letter in 'ABCD':
                if frame[7] & BITS[letter]:
                    self.pending.pop('T%d%s' % (frame[1], letter), None)
        if frame[3] != 0x30:
            return
        for letter, event in zip('ABCD', frame[5:9]):
            slot = 'T%d%s' % (frame[1], letter)
            if event == 2:
                self.pending.pop(slot, None)
            elif event == 1:
                if slot in self.CONDEMNED:
                    continue
                seen = [t for t in self.seen.get(slot, ()) if now - t < self.WINDOW]
                self.seen[slot] = seen + [now]
                if slot in self.pending or self.end.printing() or self.end.inflight:
                    continue
                if len(seen) >= self.LIMIT:
                    if now - self.told.get(slot, -self.WINDOW) >= self.WINDOW:
                        self.told[slot] = now
                        self.last = ('K1 Control: capteur de %s instable, avalement '
                                     'automatique suspendu' % slot)
                        self.end.gcode.respond_info(self.last)
                    continue
                self.pending[slot] = token = object()
                self.end.reactor.register_callback(
                    lambda t, slot=slot, token=token: self.run(slot, token), now + self.DELAY)

    def refusal(self, slot):
        end = self.end
        state = end._status('print_stats').get('state')
        if (end.inflight or end.phase in ACTIVE or state in ('printing', 'paused')
                or end.printer.lookup_object('virtual_sdcard').is_active()):
            return 'une impression ou une fin est en cours'
        if end._head() or end._route() is not None:
            return 'un filament est en tete'
        if end.clearer is not None and end.clearer.recent(slot):
            return 'il vient d etre rembobine'
        addr, bit = int(slot[1]), BITS[slot[2]]
        for number in range(1, end.boxes + 1):
            if end._sensor_mask(number, TUBES) != 0:
                return 'un tube CFS n est pas lu vide'
        mask = end._sensor_mask(addr, SLOT_SENSORS)
        if mask is None or not mask & bit:
            return 'le capteur de la case ne voit plus le filament'
        return ''

    def run(self, slot, token):
        """From the reactor: never raises."""
        if self.pending.get(slot) is not token:
            return
        end = self.end
        try:
            with end.gcode.get_mutex():
                # A removal or the board itself may have settled it meanwhile.
                if self.pending.get(slot) is not token:
                    return
                why = self.refusal(slot)
                if why:
                    text = 'K1 Control: %s insere, pas avale (%s)' % (slot, why)
                else:
                    start = end.reactor.monotonic()
                    end.gcode.run_script_from_command(
                        'BOX_SET_PRE_LOADING ADDR=%s NUM=%d ACTION=RUN' % (slot[1], BITS[slot[2]]))
                    # The board answers at once when it did not turn (document 114).
                    text = ('K1 Control: %s avale' if end.reactor.monotonic() - start > 2. else
                            'K1 Control: %s insere, le CFS n a pas tourne') % slot
            self.last = text
            end.gcode.respond_info(text)
        except Exception as error:
            self.last = 'error: %s' % error
            logging.exception('kctrl_end: swallow %s', slot)
        finally:
            if self.pending.get(slot) is token:
                del self.pending[slot]


class ClearTube:
    """At rest, takes back a filament a failed preload left in a CFS tube.

    8 December 2026, 10:30: the board swallowed B, its slot sensor went blind,
    the board gave up (RETRUDE_ERR5) and left B in the tube: CFS unusable. A
    short pull of the common motor, which asks no slot sensor, woke that sensor
    and the ordinary rewind then worked. Head empty only: nothing holds the end.
    """
    SETTLE = 45.    # a preload lasts about 32 s
    SOON = 5.
    LOOK = 15.
    COOLDOWN = 60.
    LIMIT = 3
    WINDOW = 600.
    PULLS = 8
    QUIET = 20.

    def __init__(self, end):
        self.end = end
        self.busy, self.next, self.tries, self.cleared = {}, {}, {}, {}
        self.look, self.sighted = {}, {}
        self.asked = None
        self.slips = {}
        self.pending = set()
        self.last, self.count = '', 0

    def note(self, raw):
        frame = list(raw)
        if (len(frame) == 6 and frame[0] == 0xF7 and frame[2] == 3 and frame[4] == 0x11
                and crc8(frame[2:-1]) == frame[-1]):
            if frame[3] == 0x1A:
                self.slips[frame[1]] = self.slips.get(frame[1], 0) + 1
            elif frame[3] == 0:
                self.slips.pop(frame[1], None)
            return
        if (len(frame) != 10 or any(type(b) is not int for b in frame) or frame[0] != 0xF7
                or frame[1] not in (1, 2, 3, 4) or frame[2] != 7 or frame[4] != 0x0A
                or crc8(frame[2:-1]) != frame[-1]):
            return
        addr, status = frame[1], frame[3]
        if status == 0:
            self.busy[addr] = frame[7]
            # 8 December 2026, 10:53: B left in the tube with no error and no
            # event at all. At rest the tube is looked at now and then.
            if self.end.reactor.monotonic() >= self.look.get(addr, 0.):
                self.schedule(addr, 0., True)
        elif status == 0x30:
            for letter, event in zip('ABCD', frame[5:9]):
                # Old failures are forgotten on a sign of life of the slot only:
                # nothing pulls all night on a filament that does not come.
                slot = 'T%d%s' % (addr, letter)
                if event == 1 and all(self.end.reactor.monotonic() - t >= self.WINDOW
                                      for t in self.tries.get(slot, ())):
                    self.tries.pop(slot, None)
            if 1 in frame[5:9]:
                self.schedule(addr, self.SETTLE)
        elif status != 0x50:
            self.busy[addr] = 0
            self.schedule(addr, self.SOON)

    def schedule(self, addr, delay, glance=False):
        now = self.end.reactor.monotonic()
        if (addr > self.end.boxes or addr in self.pending or now < self.next.get(addr, 0.)
                or self.end.printing() or self.end.inflight):
            return
        self.pending.add(addr)
        self.end.reactor.register_callback(lambda t: self.run(addr, glance), now + delay)

    def recent(self, slot):
        return self.end.reactor.monotonic() - self.cleared.get(slot, -self.QUIET) < self.QUIET

    def stuck(self, addr):
        """The only slot whose filament is left in a tube, head empty, or None."""
        end = self.end
        state = end._status('print_stats').get('state')
        if (end.inflight or end.phase in ACTIVE or state in ('printing', 'paused')
                or end.printer.lookup_object('virtual_sdcard').is_active()
                or end._head()):
            return None
        # A failed end leaves its route engaged (key849, 8 December 2026, 16:50).
        route = end._route()
        failed = end.run.get('route') if end.phase == 'failed' and end.run else None
        if route is not None and route not in (failed, self.asked):
            return None
        for number in range(1, end.boxes + 1):
            mask = end._sensor_mask(number, TUBES)
            if mask is None or (number != addr and mask):
                return None
            if number == addr:
                mine = mask
        for letter, bit in BITS.items():
            slot = 'T%d%s' % (addr, letter)
            if mine == bit and route in (None, slot):
                return slot
        return None

    def _release(self, addr):
        """True when the tube is empty: the host route then goes with it."""
        end = self.end
        if end._sensor_mask(addr, TUBES) != 0:
            return False
        route = end._route()
        if route is not None and int(route[1]) == addr and not end._head():
            # Same bookkeeping as the owned end; no frame, no motor.
            action = end.printer.lookup_object('box').box_action
            action.box_save.last_cmd_tmp = action.box_save.last_cmd
            action.update_filament_pos(route, None)
            action.box_save.last_cmd = None
            end._restore_auto_refill()
        return True

    def pause(self, seconds):
        self.end.reactor.pause(self.end.reactor.monotonic() + seconds)

    def run(self, addr, glance=False):
        """From the reactor: never raises."""
        end = self.end
        self.pending.discard(addr)
        again = looked = False
        self.look[addr] = end.reactor.monotonic() + self.LOOK
        try:
            with end.gcode.get_mutex():
                slot = self.stuck(addr)
                now = end.reactor.monotonic()
                self.look[addr] = now + self.LOOK
                if self.sighted.get(addr, (None,))[0] != slot:
                    self.sighted[addr] = (slot, now)
                if slot is None:
                    looked = True
                    if addr in self.slips and end._sensor_mask(addr, TUBES) == 0:
                        del self.slips[addr]
                    self.revive(addr)
                    return
                # The buttons still work: they call clear() themselves.
                if self.slips.get(addr, 0) >= SLIPS:
                    looked = True
                    return
                # A load from the screen passes here too: only a filament that
                # stays there is stuck. An error of the board needs no proof.
                if glance and now - self.sighted[addr][1] < self.LOOK:
                    looked = True
                    return
                if self.busy.get(addr):
                    again = True
                    return
                self.pause(2.)
                if self.stuck(addr) != slot:
                    return
                now = end.reactor.monotonic()
                tries = self.tries.get(slot, [])
                if len(tries) >= self.LIMIT:
                    return
                self.tries[slot] = tries + [now]
                done = self.clear(addr, slot)
                self.cleared[slot] = end.reactor.monotonic()
                if end.swallow is not None:
                    end.swallow.pending.pop(slot, None)
                if done:
                    self.count += 1
                    self.tries[slot] = []
                again = not done and len(self.tries[slot]) < self.LIMIT
                self.last = ('K1 Control: %s etait reste dans le tube, rembobine' if done else
                             'K1 Control: %s reste bloque dans le tube') % slot
                end.gcode.respond_info(self.last)
        except Exception as error:
            self.last = 'error: %s' % error
            logging.exception('kctrl_end: clear tube %d', addr)
        finally:
            # The board repeats its error on every poll: look again later only.
            if not (looked and glance):
                self.next[addr] = end.reactor.monotonic() + (0. if again else self.COOLDOWN)
            if again:
                self.schedule(addr, self.COOLDOWN)

    def revive(self, addr):
        """A slot that reads present again takes its place back in the relay.

        A blind sensor makes the stock module call the slot empty (vender none)
        and drop it from the spare groups; material and colour stay known.
        """
        end = self.end
        state = end._status('print_stats').get('state')
        if (end.phase in ACTIVE or state in ('printing', 'paused')
                or end.printer.lookup_object('virtual_sdcard').is_active()):
            return
        unit = end._status('box').get('T%d' % addr) or {}
        fields = [unit.get(name) for name in ('vender', 'material_type', 'color_value')]
        if any(not isinstance(f, (list, tuple)) or len(f) != 4 for f in fields):
            return
        lost = [i for i in range(4) if fields[0][i] == 'none'
                and not any(str(f[i]) in ('-1', 'None', 'none', '') for f in fields[1:])]
        mask = end._sensor_mask(addr, SLOT_SENSORS) if lost else None
        back = ['ABCD'[i] for i in lost if mask is not None and mask & BITS['ABCD'[i]]]
        for letter in back:
            end.gcode.run_script_from_command(
                'BOX_MODIFY_TN_DATA ADDR=%d NUM=%s PART=vender DATA=unknown' % (addr, letter))
        if back:
            end.gcode.run_script_from_command('BOX_UPDATE_SAME_MATERIAL_LIST')
            logging.info('kctrl_end: CFS %d slots %s back in the relay', addr, ''.join(back))

    def clear(self, addr, slot):
        end, bit = self.end, BITS[slot[2]]
        script = end.gcode.run_script_from_command
        motor = 'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=%d ACTION=%%s' % addr
        script('BOX_ERROR_CLEAR')
        script('BOX_SET_BOX_MODE ADDR=%d MODE=IDLE NUM=0' % addr)
        for pull in range(self.PULLS + 1):
            if self.stuck(addr) != slot:
                return self._release(addr)
            mask = end._sensor_mask(addr, SLOT_SENSORS)
            if mask is not None and mask & bit:
                script('BOX_RETRUDE_PROCESS ADDR=%d NUM=%s TRIGGER=MATERIAL' % (addr, slot[2]))
                break
            if pull < self.PULLS:
                try:
                    script(motor % 'RETRUDE')
                    self.pause(1.)
                finally:
                    script(motor % 'STOP')
        return self._release(addr)


class EndRefused(Exception):
    pass


def live_route(box, boxes=2):
    """A single engaged route, or None. Declared spool material is not a route."""
    if box.get('enable') != 1 or box.get('state') != 'connect':
        raise EndRefused('cfs_not_ready')
    routes = []
    for number in range(1, 5):
        unit = box.get('T%d' % number)
        if number <= boxes:
            if not isinstance(unit, dict) or unit.get('state') != 'connect':
                raise EndRefused('cfs_unit_missing')
        elif not unit or unit.get('state') in (None, 'None', 'disconnect'):
            continue
        else:
            raise EndRefused('unexpected_cfs_unit')
        slot = unit.get('filament', '__missing__')
        if slot == 'None':
            continue
        if slot not in ('A', 'B', 'C', 'D'):
            raise EndRefused('cfs_route_unknown')
        routes.append('T%d%s' % (number, slot))
    if len(routes) > 1:
        raise EndRefused('cfs_routes_ambiguous')
    return routes[0] if routes else None


class CutProof:
    """Console events scoped to one owned cut; box.cut_pos is never read.

    ADR-041/044 identify these events; the 2026-09-21 recovery trace proves
    release may arrive only after rewind. Confirm cut before rewind, and
    release before finalization (document 85). Deferred live end is untested.
    An old event or a successful command return alone is deliberately useless.
    """
    def __init__(self):
        self.contact = False
        self.returned = False
        self.triggered = False
        self.released = False
        self.failed = False

    def feed(self, text):
        for line in str(text).splitlines():
            line = line.strip()
            if line.startswith('// '):
                line = line[3:]
            if line.startswith('!!') or 'can not cut material' in line or 'failed' in line.lower():
                self.failed = True
            if line == '[box] cut sensor state:1':
                if self.released:
                    self.failed = True
                self.contact = True
            elif line == '[box] cut to return OK' and self.contact:
                self.returned = True
            elif line == 'Cut sensor triggered.' and self.contact:
                self.triggered = True
            elif line == '[box] cut sensor state:0' and self.returned and self.triggered:
                self.released = True

    @property
    def cut_confirmed(self):
        return self.contact and self.returned and self.triggered and not self.failed

    @property
    def complete(self):
        return self.cut_confirmed and self.released


class OwnRead(bytes):
    """A question of this module: its answer must stay the plain truth."""


class SlotGone(Exception):
    """The slot never read present again; nothing was pulled yet."""


class KctrlEnd:
    swallow = None
    clearer = None
    refill = None
    refill_until = 0.
    phase, run = 'idle', None
    rewind_refused = False
    woken = 0
    refusals = 0
    exchanging = False
    slot_waits = 0

    def __init__(self, config):
        self.printer = config.get_printer()
        self.reactor = self.printer.get_reactor()
        self.gcode = self.printer.lookup_object('gcode')
        self.enabled = config.getboolean('enabled', False)
        self.timeout = config.getfloat('timeout', 180., minval=10., maxval=300.)
        self.cut_timeout = config.getfloat('cut_proof_timeout', 5., minval=0.1, maxval=15.)
        self.settle_timeout = config.getfloat('rewind_settle_timeout', 20., minval=1., maxval=30.)
        self.boxes = config.getint('boxes', 2, minval=1, maxval=4)
        self.refill_timeout = config.getfloat('auto_refill_timeout', 3., minval=.5, maxval=10.)
        self.refill_saved = None
        self.refill_pending = False
        self.epoch = 0
        self.job = None
        self.run = None
        self.inflight = False
        self.phase = 'disabled' if not self.enabled else 'idle'
        self.reason = ''
        self.failure = ''
        self.thermal_failure = ''
        self.proof = None
        self.command_error = ''
        self.originals = {}
        self.shield = ''
        self.removed, self.calm, self.present = set(), {}, {}
        self.masked = 0
        self.flush_refused = 0
        self.flush = None
        self.printer.register_event_handler('klippy:ready', self._ready)
        self.printer.register_event_handler('klippy:shutdown', self._shutdown)
        self.printer.register_event_handler('klippy:disconnect', self._shutdown)
        self.printer.register_event_handler('gcode:cancel', self._cancel_event)

    def _ready(self):
        if not self.enabled or self.originals:
            return
        # Atomically restore all originals if any dependency or registration
        # fails. No partially wrapped START/END/CANCEL set is retained.
        for name in ('heaters', 'extruder', 'heater_bed', 'virtual_sdcard',
                     'pause_resume', 'box', 'toolhead', 'filament_switch_sensor filament_sensor_2'):
            if self.printer.lookup_object(name, None) is None:
                raise self.printer.config_error('kctrl_end: missing ' + name)
        required = ('BOX_CUT_MATERIAL', 'BOX_SET_BOX_MODE',
                    'BOX_CTRL_CONNECTION_MOTOR_ACTION', 'BOX_RETRUDE_PROCESS',
                    'BOX_ENABLE_AUTO_REFILL')
        handlers = self.gcode.ready_gcode_handlers
        for name in required:
            if not callable(handlers.get(name)):
                raise self.printer.config_error('kctrl_end: missing primitive ' + name)
        action = self.printer.lookup_object('box').box_action
        for name in ('communication_set_box_mode',
                     'communication_ctrl_connection_motor_action',
                     'communication_retrude_process', 'update_filament_pos'):
            if not callable(getattr(action, name, None)):
                raise self.printer.config_error('kctrl_end: missing primitive ' + name)
        save = getattr(action, 'box_save', None)
        if save is None or not all(hasattr(save, name) for name in ('last_cmd', 'last_cmd_tmp')):
            raise self.printer.config_error('kctrl_end: missing stock withdrawal bookkeeping')
        replacements = {'START_PRINT': self.start, 'END_PRINT': self.end,
                        'CANCEL_PRINT': self.cancel}
        installed = []
        try:
            for name in replacements:
                original = self.gcode.register_command(name, None)
                if original is None:
                    raise self.printer.config_error('kctrl_end: missing ' + name)
                self.originals[name] = original
            for name, handler in replacements.items():
                self.gcode.register_command(name, handler)
                installed.append(name)
            self.gcode.register_output_handler(self._output)
        except Exception:
            for name in installed:
                self.gcode.register_command(name, None)
            for name, original in self.originals.items():
                self.gcode.register_command(name, original)
            self.originals.clear()
            raise
        self._install_shield()

    def _install_shield(self):
        # Never worth refusing to start: the push guards stay behind it, and
        # get_status says which halves are there.
        parts = []
        bus = self.printer.lookup_object('serial_485 serial485', None)
        if bus is not None and hasattr(bus, 'kctrl_filter'):
            self.swallow = Swallow(self)
            self.clearer = ClearTube(self)
            bus.kctrl_filter = self.filter_answer
            if hasattr(bus, 'kctrl_exchange'):
                bus.kctrl_exchange = self.exchange
                self.exchanging = True
            parts.append('bus')
        if callable(self.gcode.ready_gcode_handlers.get(FLUSH)):
            self.flush = self.gcode.register_command(FLUSH, None)
            self.gcode.register_command(FLUSH, self.cmd_flush)
            parts.append('flush')
        if callable(self.gcode.ready_gcode_handlers.get(REFILL)):
            self.refill = self.gcode.register_command(REFILL, None)
            self.gcode.register_command(REFILL, self.cmd_refill)
        if bus is not None:
            self.gcode.register_command('KCTRL_CFS_SENSORS', self.cmd_sensors)
        self.shield = '+'.join(parts)
        logging.info('kctrl_end: shield installed: %s', self.shield or 'none')

    def printing(self):
        """A file runs or is paused: the stock runout handling applies."""
        if self.inflight:
            return False
        now = self.reactor.monotonic()
        sd = self.printer.lookup_object('virtual_sdcard')
        if sd.is_active():
            return True
        state = self.printer.lookup_object('print_stats').get_status(now).get('state')
        if state == 'printing':
            return True
        return state == 'paused' and sd.get_status(now).get('file_path') is not None

    def filter_answer(self, response):
        """Called by serial_485 on every answer; it must never raise."""
        try:
            raw = response.get('#msg') if isinstance(response, dict) else response
            if not isinstance(raw, (bytes, bytearray, list)):
                return response
            if self.swallow is not None:
                self.swallow.note(raw)
            if self.clearer is not None:
                self.clearer.note(raw)
            other = (self._refused_rewind(raw) or self._spent_hidden(raw)
                     or self._steady_slots(raw))
            if other is not None:
                return dict(response, **{'#msg': other}) if isinstance(response, dict) else other
            clean = state_poll_without_runout(raw)
            if clean is None or (self.printing() and not self.contradicted(clean[1])
                                 and not self._changing()):
                return response
            self.masked += 1
            if self.masked == 1 or self.masked % 100 == 0:
                logging.info('kctrl_end: CFS %d filament error masked (%d)',
                             clean[1], self.masked)
            return dict(response, **{'#msg': clean}) if isinstance(response, dict) else clean
        except Exception:
            logging.exception('kctrl_end: answer filter')
            return response

    def _refused_rewind(self, raw):
        """RETRUDE_ERR4 or ERR7 (f7 addr 03 16|1a 11 crc) to the owned rewind, as an OK.

        ERR7 (key849, filament still in the tube) came once on 8 December 2026
        on a sequence that worked in 13 s the same morning: asked again too.
        """
        if self.phase != 'rewinding' or not self.run or not self.run.get('route'):
            return None
        frame = list(raw)
        if (len(frame) != 6 or frame[:3] != [0xF7, int(self.run['route'][1]), 3]
                or frame[3] not in (0x16, 0x1A) or frame[4] != 0x11
                or crc8(frame[2:-1]) != frame[-1]):
            return None
        if frame[3] == 0x1A:
            # 40 s of motor, where a refusal turns none.
            self.run['slips'] = self.run.get('slips', 0) + 1
            if self.run['slips'] >= SLIPS:
                return None
            if self.run.get('deadline') is not None:
                self.run['deadline'] += 60.
        self.rewind_refused = True
        self.refusals += 1
        frame[3] = 0
        frame[-1] = crc8(frame[2:-1])
        return type(raw)(frame)

    def _changing(self):
        """Printing, not paused, head empty: a tool change. A runout pauses."""
        try:
            return (self._status('print_stats').get('state') == 'printing'
                    and self._status('pause_resume').get('is_paused') is False
                    and self._head() is False)
        except Exception:
            return False

    def _steady_slots(self, raw):
        """During a print the stock module never sees an idle slot removed.

        A state poll 0x30 carries one byte per slot (1 inserted, 2 removed).
        What was hidden and is still out is told at the first poll afterwards.
        """
        frame = list(raw)
        if (len(frame) != 10 or frame[0] != 0xF7 or frame[1] not in (1, 2, 3, 4)
                or frame[2] != 7 or frame[4] != 0x0A or frame[3] not in (0, 0x30)
                or crc8(frame[2:-1]) != frame[-1]):
            return None
        names = ['T%d%s' % (frame[1], letter) for letter in 'ABCD']
        active = self.printing() or self.inflight
        if frame[3] == 0:
            self.calm[frame[1]] = list(frame)
            gone = [name for name in names if name in self.removed]
            if active or not gone:
                return None
            self.removed.difference_update(gone)
            frame[3] = 0x30
            frame[5:9] = [2 if name in gone else 0 for name in names]
        else:
            if not active:
                self.removed.difference_update(
                    name for name, event in zip(names, frame[5:9]) if event)
                return None
            calm = self.calm.get(frame[1])
            route = self._route()
            before = list(frame)
            for i, name in enumerate(names):
                if frame[5 + i] == 2 and name != route and calm:
                    self.removed.add(name)
                    frame[5 + i] = 0
                elif frame[5 + i] == 1 and name in self.removed:
                    self.removed.discard(name)
                    frame[5 + i] = 0
            if frame == before:
                return None
            if not any(frame[5:9]) and calm:
                frame = list(calm)
        frame[-1] = crc8(frame[2:-1])
        return type(raw)(frame)

    def exchange(self, send, args, kwargs):
        """Around every bus question; only send() itself may raise."""
        if args and isinstance(args[0], OwnRead):
            return send(*args, **kwargs)
        slot, request = None, None
        try:
            request = list(args[0]) if args and isinstance(args[0], (bytes, bytearray, list)) else None
            if threading.current_thread() is threading.main_thread():
                slot = self._asked_slot(request)
            if slot is not None:
                self._hold(slot, request)
        except Exception:
            logging.exception('kctrl_end: before a CFS question')
        response = send(*args, **kwargs)
        try:
            attempt = slips = 0
            while slot is not None and self._refusal(slot, request, response) and attempt < REWINDS - 1:
                attempt += 1
                self.refusals += 1
                slips += self._frame(response)[3] == 0x1A
                if slips >= SLIPS:
                    break
                if not self._hold(slot, request):
                    break
                if self._frame(response)[3] == 0x1A:
                    self._overlap()
                response = send(*args, **kwargs)
            return self._slots_view(request, response)
        except Exception:
            logging.exception('kctrl_end: after a CFS question')
            return response

    def _asked_slot(self, request):
        """The slot of a load (0x10, first step) or of a rewind (0x11)."""
        # At rest nobody gains by a wait that locks the console (8 December 2026).
        if (self.inflight or not request or len(request) < 6 or request[2] != 0xFF
                or not self.printing()):
            return None
        addr, cmd, mask = request[0], request[3], request[4]
        if addr not in (1, 2, 3, 4) or cmd not in (0x10, 0x11) or (cmd == 0x10 and request[5] != 0):
            return None
        if cmd == 0x11 and mask == 0:
            route = self._route()
            return route if route is not None and int(route[1]) == addr else None
        for letter, bit in BITS.items():
            if bit == mask:
                return 'T%d%s' % (addr, letter)
        return None

    def _hold(self, slot, request):
        """Wait for the slot to read present; True when it does or is unreadable."""
        start = self.reactor.monotonic()
        seen = False
        while not self.printer.is_shutdown():
            mask = self._sensor_mask(int(slot[1]), SLOT_SENSORS)
            now = self.reactor.monotonic()
            seen = mask is None or bool(mask & BITS[slot[2]])
            if seen or now - start >= SLOT_WAIT:
                break
            self.reactor.pause(now + .3)
        waited = self.reactor.monotonic() - start
        if waited > 1.:
            self.slot_waits += 1
            logging.info('kctrl_end: waited %.1f s for the sensor of %s, seen=%s', waited, slot, seen)
            if seen and request[3] == 0x11 and request[4]:
                self._overlap()
        return seen

    def _overlap(self):
        # The stock slow pull has ended during the wait; without one under the
        # CFS withdrawal the gears keep the filament (key849).
        extruder = self._status('extruder')
        if (extruder.get('can_extrude') is True and extruder.get('target', 0) >= 150
                and abs(extruder['temperature'] - extruder['target']) <= 10 and self._head() is True):
            toolhead = self.printer.lookup_object('toolhead')
            toolhead.manual_move([None, None, None, toolhead.get_position()[3] - 15.], 2.)

    @staticmethod
    def _frame(response):
        raw = response.get('#msg') if isinstance(response, dict) else response
        return list(raw) if isinstance(raw, (bytes, bytearray, list)) else []

    def _refusal(self, slot, request, response):
        frame = self._frame(response)
        return (request[3] == 0x11 and request[4] != 0 and len(frame) == 6
                and frame[:3] == [0xF7, int(slot[1]), 3] and frame[3] in (0x16, 0x1A)
                and frame[4] == 0x11
                and crc8(frame[2:-1]) == frame[-1])

    def _slots_view(self, request, response):
        """A slot seen during this print still reads present to the stock module."""
        if not request or len(request) != 5 or request[2:] != [0xFF, 8, SLOT_SENSORS]:
            return response
        frame = self._frame(response)
        addr = request[0]
        if len(frame) != 7 or frame[:5] != [0xF7, addr, 4, 0, 8] or crc8(frame[2:-1]) != frame[-1]:
            return response
        if not self.printing():
            self.present[addr] = frame[5]
            return response
        mask = frame[5]
        self.present[addr] = self.present.get(addr, 0) | mask
        if self.reactor.monotonic() < self.refill_until and self._head() is False:
            route = self._route()
            if route is not None and int(route[1]) == addr:
                self.present[addr] &= ~BITS[route[2]]
        if self.present[addr] == mask:
            return response
        frame[5] = self.present[addr]
        frame[-1] = crc8(frame[2:-1])
        raw = response.get('#msg') if isinstance(response, dict) else response
        changed = type(raw)(frame)
        return dict(response, **{'#msg': changed}) if isinstance(response, dict) else changed

    def cmd_refill(self, gcmd):
        self.refill_until = self.reactor.monotonic() + REFILL_WINDOW
        return self.refill(gcmd)

    def _spent_hidden(self, raw):
        """While the stock picks a replacement, the spent slot reads empty."""
        frame = list(raw)
        if (len(frame) != 7 or frame[2:5] != [4, 0, 8] or crc8(frame[2:-1]) != frame[-1]
                or self.reactor.monotonic() >= self.refill_until
                or self._head() is not False):
            return None
        route = self._route()
        if route is None or int(route[1]) != frame[1] or not frame[5] & BITS[route[2]]:
            return None
        frame[5] &= ~BITS[route[2]]
        frame[-1] = crc8(frame[2:-1])
        return type(raw)(frame)

    def _sensor_mask(self, addr, position):
        """Fresh CFS sensor mask (0 slots, 1 tubes), or None when not proven."""
        bus = self.printer.lookup_object('serial_485 serial485', None)
        if bus is None or threading.current_thread() is not threading.main_thread():
            return None
        try:
            answer = bus.cmd_send_data_with_response(
                OwnRead((addr, 4, 0xFF, 8, position)), 2., False)
        except Exception:
            logging.exception('kctrl_end: CFS sensor read')
            return None
        raw = answer.get('#msg') if isinstance(answer, dict) else answer
        if not isinstance(raw, (bytes, bytearray, list)):
            return None
        frame = list(raw)
        if (len(frame) != 7 or frame[:5] != [0xF7, addr, 4, 0, 8]
                or frame[5] > 0x0F or crc8(frame[2:-1]) != frame[-1]):
            return None
        return frame[5]

    def cmd_sensors(self, gcmd):
        """Read only: what the slot and tube sensors say, through the same path."""
        for addr in range(1, self.boxes + 1):
            seen = []
            for label, position in (('cases', SLOT_SENSORS), ('tubes', TUBES)):
                mask = self._sensor_mask(addr, position)
                seen.append('%s %s' % (label, 'illisibles' if mask is None else
                                       ''.join(k for k in 'ABCD' if mask & BITS[k]) or 'aucun'))
            gcmd.respond_info('K1 Control: CFS %d, %s' % (addr, ', '.join(seen)))

    def contradicted(self, addr=None):
        """Head and tube both see the engaged slot (of CFS addr when given)."""
        try:
            route = self._route()
            if route is None or self._head() is not True:
                return False
        except EndRefused:
            return False
        except Exception:
            # Called from the stock module's reactor callbacks: never raise.
            logging.exception('kctrl_end: route unreadable')
            return False
        number = int(route[1])
        if addr not in (None, number):
            return False
        mask = self._sensor_mask(number, TUBES)
        return mask is not None and bool(mask & BITS[route[2]])

    def _slot_seen(self, run):
        """The engaged slot reads present; an unreadable sensor decides nothing."""
        self._unchanged_route(run)
        mask = self._sensor_mask(int(run['route'][1]), SLOT_SENSORS)
        self._check(run)
        return mask is None or bool(mask & BITS[run['route'][2]])

    def _wait_slot(self, run, wait=SLOT_WAIT):
        # The wait is added to the end's own deadline, then what is left of it
        # is taken back: cut and rewind keep the time they always had.
        limit = self.reactor.monotonic() + wait
        run['deadline'] += wait
        while True:
            seen = self._slot_seen(run)
            now = self.reactor.monotonic()
            if seen or now >= limit:
                run['deadline'] -= max(0., limit - now)
                return seen
            self.reactor.pause(min(now + .3, limit))

    def _step_aside(self, run):
        """Wait off the part: bed down, then the safe spot before the bin."""
        position = self._status('toolhead').get('position')
        if (not isinstance(position, (list, tuple)) or len(position) < 3
                or any(type(v) not in (int, float) or not math.isfinite(v) for v in position[:3])):
            raise EndRefused('position_unknown')
        if position[1] > BIN_EXIT_Y:
            return
        self._unchanged_route(run)
        toolhead = self.printer.lookup_object('toolhead')
        toolhead.manual_move([None, None, max(position[2], min(position[2] + 10., 290.)), None], 10.)
        toolhead.manual_move([ASIDE[0], ASIDE[1], None, None], 150.)
        toolhead.wait_moves()
        self._check(run)

    def _keep_head(self, run):
        run['retained'] = True
        self.phase = 'finalizing'
        self.proof = None
        self._leave_bin()
        for command in RETAINED_FINISH + ('M84',):
            self._script(run, command)
        if not self._thermal_stop():
            raise EndRefused('heaters_not_off')
        self.phase = 'complete'
        self._restore_auto_refill()

    def _keep_chosen(self):
        """The Mainsail switch Garder le filament; absent or unreadable: no."""
        try:
            keep = self.printer.lookup_object('kctrl_filament_keep', None)
            return keep is not None and keep.wanted() is True
        except Exception:
            return False

    def _keep_told(self, run):
        try:
            self.printer.lookup_object('kctrl_filament_keep').kept(run['route'], self.job[1])
        except Exception:
            logging.exception('kctrl_end: Garder le filament not told')

    def cmd_flush(self, gcmd):
        # Quiet on purpose: the stock module runs it from a reactor callback,
        # where an error would take Klipper down.
        if self.printing() and not self.contradicted():
            return self.flush(gcmd)
        self.flush_refused += 1
        gcmd.respond_info('K1 Control: vidage automatique du CFS refuse, filament present')

    def _status(self, name):
        obj = self.printer.lookup_object(name, None)
        if obj is None:
            raise EndRefused('missing_' + name)
        value = obj.get_status(self.reactor.monotonic())
        if not isinstance(value, dict):
            raise EndRefused('invalid_' + name)
        return value

    def _head(self):
        value = self._status('filament_switch_sensor filament_sensor_2').get('filament_detected')
        if type(value) is not bool:
            raise EndRefused('head_sensor_unknown')
        return value

    def _route(self):
        return live_route(self._status('box'), self.boxes)

    def _auto_refill(self):
        value = self._status('box').get('auto_refill')
        if type(value) is not int or value not in (0, 1):
            raise EndRefused('auto_refill_unknown')
        return value

    def _set_auto_refill(self, value, run=None):
        # A returned command proves nothing (document 48): two fresh reads do.
        command = 'BOX_ENABLE_AUTO_REFILL ENABLE=%d' % value
        if run is None:
            self.gcode.run_script_from_command(command)
            deadline = self.reactor.monotonic() + self.refill_timeout
        else:
            self._script(run, command)
            deadline = min(self.reactor.monotonic() + self.refill_timeout, run['deadline'])
        seen = 0
        while True:
            if run is not None:
                self._check(run)
            seen = seen + 1 if self._auto_refill() == value else 0
            if seen >= 2:
                return True
            now = self.reactor.monotonic()
            if now >= deadline:
                return False
            self.reactor.pause(min(now + .1, deadline))

    def _restore_auto_refill(self):
        """Never raises: puts back only a refill this owner switched off."""
        if not self.refill_pending:
            return True
        try:
            if self._auto_refill() == 1 or self._set_auto_refill(1):
                self.refill_pending = False
        except Exception as error:
            logging.info('kctrl_end: auto refill restore failed: %s', error)
        return not self.refill_pending

    def _refill_note(self):
        """Console suffix from a fresh read: never claims a state it did not see."""
        if not self.refill_pending:
            return ''
        try:
            value = self._auto_refill()
        except Exception:
            return ' ; auto-remplacement CFS non confirme'
        if value == 0:
            return ' ; auto-remplacement CFS laisse coupe, retabli au prochain depart'
        return ' ; auto-remplacement CFS encore actif'

    def start(self, gcmd):
        if not self.enabled:
            raise gcmd.error('K1 Control: candidat de fin desactive')
        if self.inflight:
            raise gcmd.error('K1 Control: finalisation encore en cours')
        # The new job's spare relay needs the refill back: proven before any heat.
        if not self._restore_auto_refill():
            raise gcmd.error('K1 Control: auto-remplacement CFS non retabli, depart refuse')
        self.refill_saved = None
        self.epoch += 1
        self.job = (self.epoch, self._status('print_stats').get('filename'))
        self.run = None
        self.phase, self.failure, self.thermal_failure = 'idle', '', ''
        # The cache belongs to the new job only. It is still not route proof.
        change = self.printer.lookup_object('kctrl_tool_change', None)
        if change is not None:
            change.last = {}
        try:
            self.originals['START_PRINT'](gcmd)
        except Exception:
            self.job = None
            self._thermal_stop()
            raise

    def end(self, gcmd):
        self._request(gcmd, 'fin')

    def cancel(self, gcmd):
        if not self.enabled:
            raise gcmd.error('K1 Control: candidat de fin desactive')
        # Abort an already-owned finalization immediately, never start another
        # cut/rewind behind it. Cancellation of the SD job remains available.
        pending = self.phase in ACTIVE
        if pending:
            self._fail('cancelled_during_end')
        try:
            self.gcode.run_script_from_command('CANCEL_PRINT_BASE')
        except Exception:
            self._fail('cancel_base_failed')
            raise
        if pending:
            return
        if self.run is None and self._retainable():
            self._retain(gcmd)
        else:
            self._request(gcmd, 'annulation')

    def _retainable(self):
        # Stock cancellation first lowers the nozzle to 140 C and then sends
        # M84: a deferred cut can only fail, and the failed owner then blocked
        # every new start until a restart lost the CFS route (2 October 2026).
        try:
            return (self._head() is True and not self._busy()
                    and self._status('pause_resume').get('is_paused') is False)
        except EndRefused:
            return False

    def _leave_bin(self):
        # Never raise the bed or move X while in the bin; refuse rather than
        # repair an already unsafe height. Not homed: no move is possible.
        toolhead = self._status('toolhead')
        if toolhead.get('homed_axes') != 'xyz':
            return
        position = toolhead.get('position')
        if (not isinstance(position, (list, tuple)) or len(position) < 3
                or any(type(v) not in (int, float) or not math.isfinite(v) for v in position[:3])):
            raise EndRefused('position_unknown')
        guard = self.printer.lookup_object('kctrl_purge_guard', None)
        latched = guard is not None and guard.get_status(
            self.reactor.monotonic()).get('bin_latched') is True
        inside = BIN_X[0] <= position[0] <= BIN_X[1] and position[1] > BIN_EXIT_Y
        if not (latched or inside):
            return
        if position[2] < BIN_MIN_Z:
            raise EndRefused('bin_exit_unsafe_bed_too_high')
        self._retained_script(BIN_EXIT)
        after = self._status('toolhead').get('position')
        if (not isinstance(after, (list, tuple)) or len(after) < 3
                or type(after[1]) not in (int, float) or after[1] > BIN_EXIT_Y
                or abs(after[0] - position[0]) > .01 or after[2] < BIN_MIN_Z):
            raise EndRefused('bin_exit_not_confirmed')

    def _retained_script(self, text):
        self.gcode.run_script_from_command(text)
        if self.command_error:
            raise EndRefused(self.command_error)
        if self.phase != 'finalizing':
            raise EndRefused(self.failure or 'end_invalidated')

    def _retain(self, gcmd):
        """Cancel with the filament kept: no BOX_*, no cut, no rewind, no retry."""
        self.reason = 'annulation'
        self.command_error = ''
        # Only an early identity refusal leaves run unset; a thermal failure
        # is never cleared here (it already shut the printer down).
        self.failure = ''
        note = ''
        try:
            route = self._resolve()
        except EndRefused as error:
            route, note = None, str(error)
        self.run = {'job': self.job, 'deadline': None, 'route': route,
                    'target': None, 'watchdog': None, 'retained': True}
        self.phase = 'finalizing'
        try:
            self._leave_bin()
            for command in RETAINED_FINISH:
                self._retained_script(command)
            if not self._thermal_stop():
                raise EndRefused('heaters_not_off')
            self.phase = 'complete'
        except Exception as error:
            if self.phase not in ('failed', 'shutdown'):
                self._fail(str(error))
        finally:
            if self.phase != 'complete':
                self._thermal_stop()
            logging.info('kctrl_end: retained cancel phase=%s route=%s note=%s failure=%s thermal=%s',
                         self.phase, route, note, self.failure, self.thermal_failure)
            if self.phase != 'complete':
                gcmd.respond_info('K1 Control: annulation incomplete (%s), chauffes coupees'
                                  % self.failure)
            elif route:
                gcmd.respond_info('K1 Control: annulation terminee, %s garde en tete, chauffes '
                                  'coupees ; nouveau depart possible directement' % route)
            else:
                gcmd.respond_info('K1 Control: annulation terminee, filament garde en tete '
                                  'sans emplacement prouve (%s) ; le depart demandera '
                                  'de confirmer son emplacement' % note)

    def _request(self, gcmd, reason):
        if not self.enabled:
            raise gcmd.error('K1 Control: candidat de fin desactive')
        if self.run is not None:
            gcmd.respond_info('K1 Control: fin deja demandee (%s)' % self.phase)
            return
        try:
            if not self.job or not self.job[1]:
                raise EndRefused('job_identity_missing')
            if self._status('print_stats').get('filename') != self.job[1]:
                raise EndRefused('job_changed')
            self.reason = reason
            self.command_error = ''
            target = self._status('extruder').get('target')
            self.run = {'job': self.job, 'deadline': self.reactor.monotonic() + self.timeout,
                        'route': None, 'target': target, 'watchdog': None}
            run = self.run
            self.phase = 'waiting'
            self.inflight = True
            run['watchdog'] = self.reactor.register_timer(self._watchdog, run['deadline'])
            # Request returns to the SD worker. It must be allowed to leave its
            # resume context; waiting inside END_PRINT would deadlock that exit.
            self.reactor.register_callback(lambda eventtime: self._finish(run))
            gcmd.respond_info('K1 Control: fin en cours de verification, retrait non termine')
        except Exception as error:
            self._fail(str(error))
            self.inflight = False
            if self.run and self.run['watchdog'] is not None:
                self.reactor.unregister_timer(self.run['watchdog'])
            gcmd.respond_info('K1 Control: fin incomplete (%s)' % self.failure)

    def _output(self, text):
        if self.phase not in ACTIVE:
            return
        for line in str(text).splitlines():
            line = line.lstrip().lower()
            if not line.startswith('!!'):
                continue
            # Named, never tolerated: key839 began the 31 October 2026 flush.
            if 'key839' in line or 'filament error' in line:
                self.command_error = 'cfs_filament_error'
            elif not self.command_error:
                self.command_error = 'firmware_reported_error'
        if self.proof is not None:
            self.proof.feed(text)

    def _check(self, run):
        if run is not self.run or run['job'] != self.job or self.phase not in ACTIVE:
            raise EndRefused('end_invalidated')
        if self.reactor.monotonic() >= run['deadline']:
            raise EndRefused('end_timeout')
        if self._status('print_stats').get('filename') != self.job[1]:
            raise EndRefused('job_changed')
        if self.command_error:
            raise EndRefused(self.command_error)

    def _busy(self):
        sd = self.printer.lookup_object('virtual_sdcard')
        # An absent resume flag is unknown, never silently treated as clear.
        resume = getattr(sd, 'do_resume_status', None)
        if type(resume) is not bool:
            raise EndRefused('resume_state_unknown')
        return sd.is_active() or resume

    def _unchanged_route(self, run):
        self._check(run)
        if self._busy() or self._status('pause_resume').get('is_paused') is not False:
            raise EndRefused('resume_or_pause_active')
        if self._route() != run['route']:
            raise EndRefused('route_changed')
        # Switched off before any effect: back on, the stock flush is armed again.
        if self._auto_refill() != 0:
            raise EndRefused('auto_refill_reenabled')

    def _resolve(self):
        route = self._route()
        if route is None:
            raise EndRefused('head_loaded_without_route')
        change = self.printer.lookup_object('kctrl_tool_change', None)
        last = dict(change.last) if change is not None else {}
        # A failed attempt can target another slot without reaching it. Do not
        # use its logical destination either. Live physical route stays primary.
        logical = None
        if last.get('outcome') == 'done':
            match = re.fullmatch(r'T([0-9]|1[0-5])', str(last.get('tool', '')))
            if match:
                logical = SLOTS[int(match.group(1))]
        mapping = self.printer.lookup_object('kctrl_slot_map', None)
        if mapping is not None:
            mapping.refresh()
            if logical and logical in mapping.map:
                if mapping.map[logical] != route:
                    raise EndRefused('mapping_route_conflict')
        return route

    def _script(self, run, text):
        self._check(run)
        self.gcode.run_script_from_command(text)
        self._check(run)

    def _wait_cut_proof(self, run, release=False):
        deadline = min(self.reactor.monotonic() + self.cut_timeout, run['deadline'])
        while not (self.proof.complete if release else self.proof.cut_confirmed):
            self._check(run)
            if self.proof.failed or self.reactor.monotonic() >= deadline:
                raise EndRefused('cutter_release_not_confirmed' if release else 'cut_not_confirmed')
            self.reactor.pause(min(self.reactor.monotonic() + .05, deadline))

    def _release_cutter(self, run):
        # Physical coordinates: no G-code offset, no X/Z/E movement. The
        # qualified safe Y withdraws the lever without a trip to the bin.
        toolhead = self.printer.lookup_object('toolhead')
        position = self._status('toolhead').get('position')
        if (not isinstance(position, (list, tuple)) or len(position) < 3
                or any(type(v) not in (int, float) or not math.isfinite(v)
                       for v in position[:3])
                or abs(position[0] - 38.) > .25
                or not 303. <= position[1] <= 306.):
            raise EndRefused('cutter_position_not_confirmed')
        self._unchanged_route(run)
        toolhead.manual_move([None, 291.5, None, None], 30.)
        toolhead.wait_moves()
        self._check(run)
        self._wait_cut_proof(run, release=True)
        after = self._status('toolhead').get('position')
        if (not isinstance(after, (list, tuple)) or len(after) < 3
                or any(type(v) not in (int, float) or not math.isfinite(v)
                       for v in after[:3])
                or abs(after[0] - position[0]) > .01
                or abs(after[1] - 291.5) > .01
                or abs(after[2] - position[2]) > .01):
            raise EndRefused('cutter_release_position_changed')

    def _separated_rewind(self, run):
        self._release_cutter(run)
        self._unchanged_route(run)
        self.phase = 'rewinding'
        addr, slot = int(run['route'][1]), run['route'][2]
        action = self.printer.lookup_object('box').box_action
        # Preserve the exact stock command until this attempt has succeeded.
        # Tn_data.filament is maintained by the host, not a physical sensor.
        saved_cmd = action.box_save.last_cmd
        # A refusal is immediate and turns no motor (documents 83 and 104):
        # only that answer is asked again, with the slow move overlapping it.
        commands = ('M83', 'M221 S100', 'G1 E-20 F5000', 'M400', 'G1 E-15 F120')
        for attempt in range(REWINDS):
            if not self._slot_seen(run):
                if commands[2:3] == ('G1 E-20 F5000',):
                    # Out of the gears first: the pull must not fight them.
                    self._withdraw(run, commands + ('M400',))
                    commands = ('M83', 'M221 S100', 'G1 E-15 F120')
                if not self._wake_slot(run):
                    raise EndRefused('slot_sensor_empty')
            self.rewind_refused = False
            # Stock Tn_Extrude drains the fast -20 mm move. The following slow
            # -15 mm move MUST remain queued while the CFS withdrawal starts.
            # A barrier there removed overlap in the physical key849 trial.
            # Exact installed stock distances/speeds, but no stock temperature
            # floor, no hidden XYZ and no combined BOX_RETRUDE_MATERIAL call.
            self._withdraw(run, commands)
            self._unchanged_route(run)
            # G-code wrappers discard the boolean transport result. Call these
            # same elementary methods directly and require an explicit True ACK.
            for name, args in (
                    ('communication_set_box_mode', (addr, 'IDLE')),
                    ('communication_ctrl_connection_motor_action', (addr, 'STOP')),
                    ('communication_retrude_process', (addr, slot, 'MATERIAL'))):
                self._unchanged_route(run)
                result = getattr(action, name)(*args)
                self._check(run)
                if result is not True:
                    raise EndRefused('cfs_ack_not_confirmed_' + name)
            # Drain the slow extruder move only AFTER the CFS acknowledgement;
            # an early ACK must not permit parking while extrusion still runs.
            self._script(run, 'M400')
            if not self.rewind_refused:
                break
            commands = ('M83', 'M221 S100', 'G1 E-15 F120')
        else:
            raise EndRefused('rewind_refused_by_cfs')
        # All three acknowledgements have succeeded. The exact stock wrapper
        # then calls update_filament_pos(route, None) and clears last_cmd.
        # Elementary communication_retrude_process does neither: waiting for
        # its cached route to clear caused the real 2026-09-23 false timeout.
        # Require a stable empty head first; never commit a failed withdrawal.
        deadline = min(self.reactor.monotonic() + self.settle_timeout, run['deadline'])
        clear_since = None
        committed = False
        while True:
            self._check(run)
            if self._busy() or self._status('pause_resume').get('is_paused') is not False:
                raise EndRefused('resume_or_pause_active')
            route = self._route()
            if route not in (None, run['route']):
                raise EndRefused('route_changed_during_rewind')
            if committed and route is not None:
                raise EndRefused('route_reappeared_after_rewind')
            if self.proof.failed or not self.proof.complete:
                raise EndRefused('cutter_release_lost')
            clear = not self._head()
            now = self.reactor.monotonic()
            if clear:
                if clear_since is None:
                    clear_since = now
                if now - clear_since >= .5:
                    if committed:
                        return
                    if action.box_save.last_cmd != saved_cmd:
                        raise EndRefused('stock_command_changed_during_rewind')
                    # Same bookkeeping and order as the installed stock
                    # BoxAction.box_retrude_material success branch. This
                    # primitive only updates Tn_data, with no serial/motion.
                    action.box_save.last_cmd_tmp = saved_cmd
                    action.update_filament_pos(run['route'], None)
                    action.box_save.last_cmd = None
                    self._check(run)
                    if self._route() is not None or self._head():
                        raise EndRefused('rewind_bookkeeping_not_confirmed')
                    committed = True
                    clear_since = now
                    logging.info('kctrl_end: acknowledged withdrawal committed route=%s', run['route'])
            else:
                clear_since = None
            if now >= deadline:
                raise EndRefused('rewind_not_confirmed')
            self.reactor.pause(min(now + .1, deadline))

    def _withdraw(self, run, commands):
        self._script(run, 'SAVE_GCODE_STATE NAME=kctrl_end_withdraw')
        try:
            for command in commands:
                self._unchanged_route(run)
                extruder = self._status('extruder')
                actual = extruder.get('temperature')
                if (extruder.get('target') != run['target']
                        or extruder.get('can_extrude') is not True
                        or type(actual) not in (int, float) or not math.isfinite(actual)
                        or abs(actual - run['target']) > 5.):
                    raise EndRefused('temperature_changed_during_withdraw')
                self._script(run, command)
        finally:
            # Restore parser state only; MOVE=0 can never raise the bed.
            self.gcode.run_script_from_command(
                'RESTORE_GCODE_STATE NAME=kctrl_end_withdraw MOVE=0')

    def _wake_slot(self, run):
        """Short pulls of the common motor, which asks no slot sensor.

        Thomas, 15 December 2026: the sensor of B usually comes back once the
        spool is pulled. Head already cut and backed out of the gears.
        """
        addr = int(run['route'][1])
        motor = 'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=%d ACTION=%%s' % addr
        self._script(run, 'BOX_ERROR_CLEAR')
        self._script(run, 'BOX_SET_BOX_MODE ADDR=%d MODE=IDLE NUM=0' % addr)
        for round_ in range(WAKE_ROUNDS):
            # Between rounds the sensor may come back alone (277 s on 14 December).
            if round_ and self._wait_slot(run, WAKE_PAUSE):
                return True
            for _ in range(WAKE_PULLS):
                try:
                    self._script(run, motor % 'RETRUDE')
                    self.reactor.pause(self.reactor.monotonic() + 1.)
                finally:
                    self.gcode.run_script_from_command(motor % 'STOP')
                if self._slot_seen(run):
                    self.woken += 1
                    logging.info('kctrl_end: slot sensor of %s woken by a pull', run['route'])
                    return True
        return False

    def _finish(self, run):
        try:
            while self._busy():
                self._check(run)
                self.reactor.pause(min(self.reactor.monotonic() + .1, run['deadline']))
            # Serialize every physical action against manual commands and new
            # starts. The independent heater watchdog does not take this mutex.
            with self.gcode.get_mutex():
                self._check(run)
                if self._busy() or self._status('pause_resume').get('is_paused') is not False:
                    raise EndRefused('resume_or_pause_active')
                # Before any cut or BOX_* effect: with the refill on, a CFS
                # filament error here launches the stock flush (ADR-076).
                self.refill_saved = self._auto_refill()
                if self.refill_saved == 1:
                    self.refill_pending = True
                    if not self._set_auto_refill(0, run):
                        raise EndRefused('auto_refill_not_disabled')
                head = self._head()
                if not head:
                    if self._route() is not None:
                        raise EndRefused('head_empty_but_route_engaged')
                else:
                    run['route'] = self._resolve()
                    if self.reason == 'fin' and self._keep_chosen():
                        # Garder le filament: nothing cut, nothing rewound.
                        run['chosen'] = True
                        self._keep_head(run)
                        self._keep_told(run)
                        return
                    if self._status('toolhead').get('homed_axes') != 'xyz':
                        raise EndRefused('axes_not_referenced')
                    temp = self._status('extruder').get('target')
                    if isinstance(temp, bool) or not isinstance(temp, (float, int)) or not math.isfinite(temp) or not 150 <= temp <= 320:
                        raise EndRefused('approved_temperature_missing')
                    if temp != run['target']:
                        raise EndRefused('temperature_target_changed')
                    if not self._slot_seen(run):
                        self._step_aside(run)
                        run['blind'] = not self._wait_slot(run, END_SLOT_WAIT)
                    self._script(run, 'SET_FILAMENT_SENSOR SENSOR=filament_sensor_2 ENABLE=0')
                    self.phase = 'heating'
                    # Keep the already-approved print target; do not invent a
                    # 200 C floor or reheat a cancelled, already-cold nozzle.
                    while True:
                        self._unchanged_route(run)
                        extruder = self._status('extruder')
                        if extruder.get('target') != run['target']:
                            raise EndRefused('temperature_target_changed')
                        actual = extruder.get('temperature')
                        if type(actual) not in (int, float) or not math.isfinite(actual):
                            raise EndRefused('temperature_invalid')
                        if extruder.get('can_extrude') is True and abs(actual - temp) <= 5.:
                            break
                        self.reactor.pause(min(self.reactor.monotonic() + .1, run['deadline']))
                    self._unchanged_route(run)
                    self.phase = 'cutting'
                    self.proof = CutProof()
                    self._script(run, 'BOX_CUT_MATERIAL')
                    # A successful cut can keep its sensor engaged until the
                    # rewind finishes. Waiting for release here deadlocks the
                    # valid stock sequence observed on 2026-09-21.
                    self._wait_cut_proof(run)
                    self._unchanged_route(run)
                    extruder = self._status('extruder')
                    actual = extruder.get('temperature')
                    if (extruder.get('target') != run['target']
                            or extruder.get('can_extrude') is not True
                            or type(actual) not in (int, float)
                            or not math.isfinite(actual)
                            or abs(actual - run['target']) > 5.):
                        raise EndRefused('temperature_changed_after_cut')
                    try:
                        self._separated_rewind(run)
                    except SlotGone:
                        self._keep_head(run)
                        return
                    self.proof = None
                self.phase = 'finalizing'
                # BOX_END is inside this macro. It is permitted only after two
                # fresh observations prove no head filament AND no CFS route.
                self._check(run)
                if self._head() or self._route() is not None:
                    raise EndRefused('final_state_changed')
                self._script(run, 'END_PRINT_NO_M84')
                self._script(run, 'M84')
                if not self._thermal_stop():
                    raise EndRefused('heaters_not_off')
                self.phase = 'complete'
                self._restore_auto_refill()
        except Exception as error:
            if self.phase not in ('failed', 'shutdown'):
                self._fail(str(error))
        finally:
            self.proof = None
            if self.phase != 'complete':
                self._thermal_stop()
            if run['watchdog'] is not None:
                self.reactor.unregister_timer(run['watchdog'])
            self.inflight = False
            logging.info('kctrl_end: phase=%s route=%s failure=%s thermal=%s',
                         self.phase, run['route'], self.failure, self.thermal_failure)
            self.gcode.respond_info('K1 Control: fin %s%s%s' % (
                'incomplete' if self.phase != 'complete' else
                ('terminee, %s garde en tete (Garder le filament) ; chauffes coupees'
                 % run['route']) if run.get('chosen') else
                ('terminee, %s garde en tete : case lue vide, retrait impossible ; chauffes coupees'
                 % run['route']) if run.get('retained') else
                'terminee, tete vide et chauffes coupees',
                (' (' + self.failure + ')') if self.failure else '', self._refill_note()))

    def _thermal_stop(self):
        try:
            self.printer.lookup_object('heaters').turn_off_all_heaters()
            if any(self._status(name).get('target') != 0 for name in ('extruder', 'heater_bed')):
                raise EndRefused('targets_not_zero')
            return True
        except Exception as error:
            self.thermal_failure = str(error)
            self.printer.invoke_shutdown('K1 Control: arret thermique de fin non confirme')
            return False

    def _fail(self, reason):
        self.phase, self.failure = 'failed', reason
        self._thermal_stop()

    def _watchdog(self, eventtime):
        deadline = self.run.get('deadline') if self.run else None
        if self.phase in ACTIVE and deadline is not None and eventtime < deadline:
            return deadline
        if self.phase in ACTIVE:
            self._fail('end_timeout')
        return self.reactor.NEVER

    def _cancel_event(self, *args):
        # Creality GCodeDispatch.invoke_cancel emits this BEFORE waiting for
        # the G-code mutex. Stop heaters even when a stock action holds it.
        if self.enabled and self.inflight:
            self._fail('cancelled_during_end')

    def _shutdown(self, *args):
        if self.phase in ACTIVE:
            self.phase, self.failure = 'shutdown', 'printer_shutdown_or_disconnect'
        self.job = None

    def get_status(self, eventtime=None):
        return {'enabled': self.enabled, 'phase': self.phase, 'reason': self.reason,
                'failure': self.failure, 'thermal_failure': self.thermal_failure,
                'job_epoch': self.epoch, 'pending': self.inflight,
                'slot': self.run['route'] if self.run else None,
                'retained': bool(self.run and self.run.get('retained')),
                'kept_by_choice': bool(self.run and self.run.get('chosen')),
                'auto_refill_saved': self.refill_saved,
                'auto_refill_restore_pending': self.refill_pending,
                'physical_validation': False, 'revision': 'garder-le-filament-v1',
                'shield': self.shield, 'cfs_errors_masked': self.masked,
                'stock_flush_refused': self.flush_refused,
                'slot_waits': self.slot_waits, 'exchange': self.exchanging,
                'rewinds_retried': self.refusals, 'slots_woken': self.woken, 'relay_shield': self.refill is not None,
                'swallow': self.swallow.last if self.swallow else None,
                'tube': self.clearer.last if self.clearer else None,
                'tubes_cleared': self.clearer.count if self.clearer else 0,
                'wrapped': sorted(self.originals)}


def load_config(config):
    return KctrlEnd(config)
