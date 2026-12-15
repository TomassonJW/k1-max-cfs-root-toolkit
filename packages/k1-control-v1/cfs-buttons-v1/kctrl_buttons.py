"""K1 Control: the REMBOBINER and DEBLOQUER buttons of Mainsail.

KCTRL_REWIND takes the only engaged filament back to its CFS slot. Left in a
tube, head empty: cold, no axis moves. In the head: X and Y homed, nozzle hot,
cutter, hot pull, rewind, heaters off: the manoeuvre of 7 December 2026, 19:20.
KCTRL_UNBLOCK clears the CFS error, stops its motors and takes a filament out
of a tube; it never heats and never moves an axis.

Both refuse during a print, a pause or an end, and say so without an error.
The sensors are read, and a tube cleared, by kctrl_end.
"""
import importlib
import logging

TUBES, SLOTS = 1, 0
BITS = {'A': 1, 'B': 2, 'C': 4, 'D': 8}
OUT_Y = 273.
LOW_Z = 35.
PLA = '000001'
HOT_PLA, HOT_OTHER = 220, 240
SLOT_WAIT = 60.
# 15 December 2026, Thomas: a blind slot sensor never stops a rewind. After the
# cut and the retract, short pulls of the common motor wake it.
PULLS, ROUNDS, ROUND_PAUSE = 8, 4, 30.


class Refused(Exception):
    pass


class KctrlButtons:
    def __init__(self, config):
        self.printer = config.get_printer()
        self.reactor = self.printer.get_reactor()
        self.gcode = self.printer.lookup_object('gcode')
        self.proof = None
        self.last = ''
        self.gcode.register_command('KCTRL_REWIND', self.cmd_rewind)
        self.gcode.register_command('KCTRL_UNBLOCK', self.cmd_unblock)
        self.printer.register_event_handler('klippy:ready', self._ready)

    def _ready(self):
        self.gcode.register_output_handler(self._output)

    def _output(self, text):
        if self.proof is not None:
            self.proof.feed(text)

    def _status(self, name):
        return self.printer.lookup_object(name).get_status(self.reactor.monotonic())

    def _say(self, text):
        self.last = text
        self.gcode.respond_info('K1 Control: ' + text)

    def _script(self, *lines):
        for line in lines:
            self.gcode.run_script_from_command(line)

    def _end(self):
        end = self.printer.lookup_object('kctrl_end', None)
        if end is None or getattr(end, 'clearer', None) is None:
            raise Refused('le module de fin n est pas charge')
        return end

    def _rest(self, end):
        state = self._status('print_stats').get('state')
        if (end.inflight or end.phase in ('waiting', 'heating', 'cutting', 'rewinding', 'finalizing')
                or state not in ('standby', 'complete', 'cancelled', 'error')
                or self._status('pause_resume').get('is_paused') is not False
                or self.printer.lookup_object('virtual_sdcard').is_active()):
            raise Refused('une impression, une pause ou une fin est en cours')

    def _engaged(self, end):
        """Slots whose tube is occupied, over every CFS."""
        found = []
        for addr in range(1, end.boxes + 1):
            mask = end._sensor_mask(addr, TUBES)
            if mask is None:
                raise Refused('les capteurs du CFS %d ne repondent pas' % addr)
            found += ['T%d%s' % (addr, k) for k in 'ABCD' if mask & BITS[k]]
        return found

    def _seen(self, end, slot):
        mask = end._sensor_mask(int(slot[1]), SLOTS)
        return mask is not None and bool(mask & BITS[slot[2]])

    def _pause(self, seconds):
        self.reactor.pause(self.reactor.monotonic() + seconds)

    def _run(self, action):
        try:
            end = self._end()
            self._rest(end)
            action(end)
        except Refused as why:
            self._say('rien fait, %s' % why)

    # DEBLOQUER

    def cmd_unblock(self, gcmd):
        self._run(self._unblock)

    def _unblock(self, end):
        self._script('BOX_ERROR_CLEAR')
        for addr in range(1, end.boxes + 1):
            self._script('BOX_SET_BOX_MODE ADDR=%d MODE=IDLE NUM=0' % addr,
                         'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=%d ACTION=STOP' % addr)
        # The automatic unblocking may have given up: it starts afresh.
        end.clearer.tries.clear()
        end.clearer.next.clear()
        engaged = self._engaged(end)
        if not engaged:
            self._say('CFS debloque, tubes vides')
        elif end._head():
            self._say('erreur du CFS effacee ; %s est en tete, REMBOBINER pour le retirer'
                      % ' et '.join(engaged))
        elif len(engaged) > 1:
            self._say('erreur du CFS effacee, mais plusieurs tubes sont occupes (%s) : en retirer '
                      'un a la main' % ' et '.join(engaged))
        else:
            self._from_tube(end, engaged[0])

    def _from_tube(self, end, slot):
        # An end that failed leaves its route engaged: this press says it may go.
        end.clearer.asked = slot
        try:
            done = end.clearer.clear(int(slot[1]), slot)
        finally:
            end.clearer.asked = None
        self._settled(end, slot)
        if done:
            self._say('%s rembobine, tube vide' % slot)
        else:
            self._say('%s reste dans le tube : bouger le filament a l entree de la case, puis '
                      'DEBLOQUER' % slot)

    def _settled(self, end, slot):
        # What this rewind wakes up must not be swallowed again at once.
        end.clearer.cleared[slot] = self.reactor.monotonic()
        if end.swallow is not None:
            end.swallow.pending.pop(slot, None)

    # REMBOBINER

    def cmd_rewind(self, gcmd):
        self._run(self._rewind)

    def _rewind(self, end):
        engaged, head = self._engaged(end), end._head()
        if not engaged:
            raise Refused('un filament est en tete mais aucun tube ne le voit' if head
                          else 'tete et tubes sont deja vides')
        if len(engaged) > 1:
            raise Refused('plusieurs tubes sont occupes (%s)' % ' et '.join(engaged))
        slot, route = engaged[0], end._route()
        if route not in (None, slot):
            raise Refused('le CFS annonce %s mais le tube occupe est %s' % (route, slot))
        if not head:
            self._from_tube(end, slot)
            return
        # Blind or not, the cut goes on: the pulls after it wake the sensor.
        self._wake(end, slot)
        try:
            self._hot_rewind(end, slot, route)
        finally:
            # Whatever happened above, nothing is left hot.
            self._script('TURN_OFF_HEATERS')

    def _wake(self, end, slot):
        """The slot sensor, which the board asks before any rewind."""
        limit = self.reactor.monotonic() + SLOT_WAIT
        pulls = 0
        while not self._seen(end, slot):
            if self.reactor.monotonic() >= limit:
                return False
            if pulls < 3:
                # Takes up the slack of the buffer only; woke B on 7 December.
                pulls += 1
                self._script('BOX_SET_BOX_MODE ADDR=%s MODE=IDLE NUM=0' % slot[1],
                             'BOX_RETRUDE_PROCESS ADDR=%s NUM=0 TRIGGER=BUFFER' % slot[1])
            self._pause(2.)
        return True

    def _pull_awake(self, end, slot):
        motor = 'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=%s ACTION=%%s' % slot[1]
        self._script('BOX_ERROR_CLEAR', 'BOX_SET_BOX_MODE ADDR=%s MODE=IDLE NUM=0' % slot[1])
        for round_ in range(ROUNDS):
            if round_:
                self._pause(ROUND_PAUSE)
            for _ in range(PULLS):
                try:
                    self._script(motor % 'RETRUDE')
                    self._pause(1.)
                finally:
                    self._script(motor % 'STOP')
                if self._seen(end, slot):
                    logging.info('kctrl_buttons: slot sensor of %s woken by a pull', slot)
                    return True
        return self._seen(end, slot)

    def _hot(self, slot):
        types = (self._status('box').get('T' + slot[1]) or {}).get('material_type')
        kind = types['ABCD'.index(slot[2])] if isinstance(types, (list, tuple)) and len(types) == 4 else None
        return HOT_PLA if kind == PLA else HOT_OTHER

    def _home(self):
        # The head may be in the bin: out by Y alone, then only X or Z.
        toolhead = self._status('toolhead')
        axes, position = toolhead.get('homed_axes') or '', toolhead.get('position')
        if 'x' not in axes or 'y' not in axes:
            # The stock override homes Y before X, then loads the default mesh:
            # cleared only after it, before any other move.
            self._script('G28 X Y', 'BED_MESH_CLEAR', 'M400')
            return
        self._script('BED_MESH_CLEAR', 'G90')
        if position[1] > OUT_Y:
            self._script('G1 Y%d F6000' % OUT_Y, 'M400')
        if 'z' in axes and position[2] < LOW_Z:
            self._script('G1 Z%d F600' % LOW_Z, 'M400')

    def _hot_rewind(self, end, slot, route):
        addr = slot[1]
        hot = self._hot(slot)
        self._say('retrait de %s, buse a %d degres, coupe puis rembobinage' % (slot, hot))
        self._script('SAVE_GCODE_STATE NAME=kctrl_buttons')
        try:
            self._home()
            self._script('M109 S%d' % hot)
            self.proof = importlib.import_module(type(end).__module__).CutProof()
            self._script('BOX_CUT_MATERIAL', 'M400')
            if not self.proof.cut_confirmed:
                raise Refused('la coupe n est pas confirmee, %s reste en tete' % slot)
            retract = ('M83', 'M221 S100', 'G1 E-20 F5000', 'M400', 'G1 E-15 F120')
            if not self._seen(end, slot):
                # Out of the gears first: the pull must not fight them.
                self._script(*(retract + ('M400',)))
                if not self._pull_awake(end, slot):
                    raise Refused('coupe faite, mais le capteur de %s ne revient pas : '
                                  'DEBLOQUER, puis REMBOBINER' % slot)
                retract = ('M83', 'M221 S100', 'G1 E-15 F120')
            # No M400 after the slow pull: it must overlap the CFS withdrawal,
            # or the gears keep the filament (key849).
            self._script(*(retract + (
                         'BOX_SET_BOX_MODE ADDR=%s MODE=IDLE NUM=0' % addr,
                         'BOX_CTRL_CONNECTION_MOTOR_ACTION ADDR=%s ACTION=STOP' % addr,
                         'BOX_RETRUDE_PROCESS ADDR=%s NUM=%s TRIGGER=MATERIAL' % (addr, slot[2]),
                         'M400')))
        finally:
            self.proof = None
            self._script('TURN_OFF_HEATERS')
            if 'y' in (self._status('toolhead').get('homed_axes') or ''):
                self._script('G90', 'G1 Y%d F6000' % OUT_Y, 'M400')
            self._script('RESTORE_GCODE_STATE NAME=kctrl_buttons MOVE=0')
        self._pause(1.)
        self._settled(end, slot)
        if end._head() or end._sensor_mask(int(addr), TUBES) != 0:
            raise Refused('%s a ete coupe mais n est pas revenu en entier' % slot)
        if route is not None:
            # Same bookkeeping as the stock unload; no frame, no motor.
            action = self.printer.lookup_object('box').box_action
            action.box_save.last_cmd_tmp = action.box_save.last_cmd
            action.update_filament_pos(route, None)
            action.box_save.last_cmd = None
        self._say('%s rembobine, tete vide, chauffes coupees' % slot)
        logging.info('kctrl_buttons: %s rewound from the head', slot)

    def get_status(self, eventtime=None):
        return {'revision': 'cfs-buttons-v1', 'last': self.last}


def load_config(config):
    return KctrlButtons(config)
