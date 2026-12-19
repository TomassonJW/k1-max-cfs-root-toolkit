"""Garder le Z (ADR-088, document 120), Thomas, 17 December 2026.

Every owned start takes its height reference by pressing the nozzle on the
plate (CX_ROUGH_G28 then ACCURATE_G28), which needs a nozzle cleaned by hand
first (ADR-045). With this mode on, a print that ends normally keeps that
reference for the next one: its final M84 is skipped, so the motors stay
powered and Klipper still holds the very Z it measured. The next start homes
X and Y again and leaves Z alone: no contact, no cleaning.

Nothing is pretended. The kept reference is the one Klipper still holds, never
a position declared again (no SET_KINEMATIC_POSITION, no FORCE_MOVE). Anything
that loses it or casts a doubt on it turns the mode off, with the reason, so
the Mainsail switch is off whenever the next start will press the plate:

- the motors switched off (M84, M18, an emergency stop, a Klipper restart);
- a cancelled print, or a print that ended without its normal end;
- a Z homing or an ACCURATE_G28 outside a start's own reference.

The mode itself is never saved: Klipper starts with it off.

The switch is an output_pin without a pin, `output_pin garder_le_z`, which
Mainsail 2.18 draws in its Miscellaneous panel; its SET_PIN only changes this
mode. States, in printer["kctrl_z_keep"].state:

- off: nothing changes, every start presses the plate.
- waiting: on; the next print that ends normally keeps its Z. A start in this
  state still presses the plate: clean nozzle.
- armed: a Z is kept; the next start does not press the plate.
- in_use: the running print started from a kept Z; its normal end keeps it
  again.

garder-le-filament-v1 (ADR-089, document 121), Thomas: a start from a kept Z
still prints on a bed at its temperature, and long enough there for the plate
to settle. That start no longer waits for the bed before anything else: the
bed heats while X and Y are homed and the filament loads or purges
(KCTRL_BED_SOAK_ARM), and KCTRL_BED_SOAK holds the prime line, and so the
first part, until the bed has held its target for bed_soak seconds (25 by
default). A start that presses the plate keeps its full wait before the
contact.
"""

import logging
import math

REVISION = 'sans-purge-v1'
PIN = 'garder_le_z'
# A Z offset changed during the print (Mainsail's babystep) is carried to the
# next start of the same mesh profile, within this distance of the profile's
# saved Z. Beyond it the saved Z is used and the start says so.
CARRY_LIMIT = .10
WATCH_SECONDS = 1.
JOB_ACTIVE = ('printing', 'paused')
# The bed counts as at its target from 1 C under it, as Klipper's own M190
# settles, and loses it again 3 C under it.
SOAK_REACHED, SOAK_LOST = 1., 3.
SOAK_POLL = .5
SOAK_TIMEOUT = 900.


class Refused(Exception):
    pass


class ZKeep:
    def __init__(self, config):
        self.printer = config.get_printer()
        self.reactor = self.printer.get_reactor()
        self.gcode = self.printer.lookup_object('gcode')
        self.state = 'off'
        self.note = 'coupe au demarrage de Klipper'
        self.kept = None
        self.seen_job = False
        self.message = None
        self.armed_count = self.used_count = 0
        self.originals = {}
        self.bed_soak = config.getfloat('bed_soak', 25., minval=20., maxval=600.)
        self.soak = None
        self.soak_count = 0
        self.timer = self.reactor.register_timer(self._watch, self.reactor.NEVER)
        self.printer.add_object('output_pin ' + PIN, self)
        self.gcode.register_mux_command('SET_PIN', 'PIN', PIN, self.cmd_set_pin,
                                        desc='Garder le Z entre deux impressions (1) ou non (0)')
        for name, handler, desc in (
                ('KCTRL_Z_KEEP', self.cmd_mode, 'Garder le Z: ENABLE=1 ou 0, sans parametre l etat'),
                ('KCTRL_Z_KEEP_BEGIN', self.cmd_begin, 'Depart: verifie le Z garde (START_PRINT)'),
                ('KCTRL_Z_KEEP_USE', self.cmd_use, 'Depart: X et Y refaits, Z garde (START_PRINT)'),
                ('KCTRL_BED_SOAK_ARM', self.cmd_soak_arm,
                 'Depart du Z garde: compte le temps du plateau a sa consigne (START_PRINT)'),
                ('KCTRL_BED_SOAK', self.cmd_soak,
                 'Depart du Z garde: attend le plateau a sa consigne depuis bed_soak s (START_PRINT)')):
            self.gcode.register_command(name, handler, desc=desc)
        self.printer.register_event_handler('klippy:connect', self._connect)
        self.printer.register_event_handler('stepper_enable:motor_off', self._motor_off)
        self.printer.register_event_handler('homing:home_rails_end', self._homed)
        self.printer.register_event_handler('gcode:cancel', self._cancelled)
        self.printer.register_event_handler('klippy:shutdown', self._gone)
        self.printer.register_event_handler('klippy:disconnect', self._gone)

    # -- reading ------------------------------------------------------------

    def _status(self, name):
        value = self.printer.lookup_object(name).get_status(self.reactor.monotonic())
        if not isinstance(value, dict):
            raise Refused('etat illisible: ' + name)
        return value

    def _job_active(self):
        try:
            return self._status('print_stats').get('state') in JOB_ACTIVE
        except Exception:
            return True       # unknown: assume a job, the stricter reading

    def _reference(self):
        """The Z Klipper holds is still the one a start measured."""
        if set(self._status('toolhead').get('homed_axes', '')) != set('xyz'):
            raise Refused('axes non references')
        if self._status('kctrl_start').get('reference_valid') is not True:
            raise Refused('reference de depart perdue')
        # Stock homing_override moves Z with FORCE_MOVE when this flag is down,
        # before any X or Y homing: never home X and Y on a Z it would shift.
        flag = self._status('gcode_macro xyz_ready').get('z_ready')
        if flag is None or int(flag) != 1:
            raise Refused('indicateur Z stock non pret')

    def _capture(self):
        """What the next start of the same profile reuses."""
        self._reference()
        profile = str(self._status('gcode_macro START_PRINT').get('active_profile', 'none'))
        if not profile or profile == 'none':
            raise Refused('profil de maillage inconnu')
        saved = self._status('save_variables').get('variables', {}).get('z_' + profile)
        live = self._status('gcode_move').get('homing_origin')
        live = live[2] if isinstance(live, (list, tuple)) and len(live) > 2 else None
        if not all(type(v) in (int, float) and math.isfinite(v) for v in (saved, live)):
            raise Refused('Z du profil illisible')
        carried = abs(live - saved) <= CARRY_LIMIT + 1e-9
        return {'profile': profile, 'z': float(live if carried else saved),
                'saved_z': float(saved), 'end_z': float(live), 'carried': carried,
                'file': self._status('print_stats').get('filename')}

    # -- state ----------------------------------------------------------------

    def _say(self, text, display=True):
        self.gcode.respond_info('K1 Control: ' + text)
        if display:
            self._display(text)

    def _display(self, text):
        """Mainsail shows display_status.message at the top of its status panel."""
        try:
            status = self.printer.lookup_object('display_status')
        except Exception:
            return
        current = getattr(status, 'message', None)
        if text is None:
            if current is not None and current == self.message:
                status.message = None
            self.message = None
            return
        status.message = self.message = text

    def _set_state(self, state, note):
        self.state, self.note = state, note
        self._schedule()
        logging.info('kctrl_z_keep: %s (%s) kept=%s', state, note, self.kept)

    def _schedule(self):
        if self.state in ('waiting', 'in_use') or self.soak is not None:
            self.reactor.update_timer(self.timer, self.reactor.monotonic() + WATCH_SECONDS)
        else:
            self.reactor.update_timer(self.timer, self.reactor.NEVER)

    def _tell_filament(self, reason):
        """Garder le filament and Sans purge only live on a kept Z (ADR-090)."""
        try:
            self.printer.lookup_object('kctrl_filament_keep').z_off(reason)
        except Exception:
            logging.info('kctrl_z_keep: Garder le filament not told')

    def _off(self, reason):
        if self.state == 'off':
            return
        self.kept = None
        self.seen_job = False
        self._set_state('off', reason)
        self._tell_filament(reason)
        self._say('Garder le Z coupe (%s) : la prochaine impression palpe, nettoyer la buse'
                  % reason)

    def doubt(self, reason):
        """A Z homing or a motor stop: the kept or coming Z is no longer sure."""
        if self.state == 'off':
            return
        if self.state == 'waiting' and not self._job_active():
            return          # nothing kept yet, and the next start presses anyway
        self._off(reason)

    # -- events ---------------------------------------------------------------

    def _connect(self):
        for name in ('M84', 'M18'):
            original = self.gcode.register_command(name, None)
            if original is None:
                raise self.printer.config_error('kctrl_z_keep: missing ' + name)
            self.originals[name] = original
            self.gcode.register_command(name, self._motors(name),
                                        desc='Moteurs coupes, sauf fin gardee par Garder le Z')

    def _motor_off(self, *args):
        self.doubt('moteurs coupes')

    def _homed(self, homing, rails):
        try:
            names = [rail.get_name() for rail in rails]
        except Exception:
            names = ['stepper_z']
        if not any(str(name).startswith('stepper_z') for name in names):
            return
        try:
            if self._status('kctrl_start').get('phase') == 'planned':
                return      # the start's own reference, nozzle cleaned by hand
        except Exception:
            pass
        self.doubt('Z repalpe hors depart')

    def _cancelled(self, *args):
        if self.soak is not None:
            self.soak['stopped'] = 'impression annulee'
        if self.state != 'off':
            self._off('impression annulee')

    def _gone(self, *args):
        self.kept = None
        self.seen_job = False
        self.soak = None
        self.state, self.note = 'off', 'Klipper arrete'
        self._tell_filament('Klipper arrete')

    def _watch(self, eventtime):
        self._soak_update(eventtime)
        if self.soak is not None and self.soak.get('stopped'):
            # A wait still running holds its own copy and reports it.
            self.soak = None
        following = self._watch_job(eventtime)
        if self.soak is not None:
            return min(following, eventtime + WATCH_SECONDS)
        return following

    def _watch_job(self, eventtime):
        """A job that ends without its normal end does not keep its Z."""
        if self.state not in ('waiting', 'in_use'):
            return self.reactor.NEVER
        try:
            job = self._status('print_stats').get('state')
            if job in JOB_ACTIVE:
                self.seen_job = True
                return eventtime + WATCH_SECONDS
            if not self.seen_job:
                return eventtime + WATCH_SECONDS
            end = self._status('kctrl_end')
            if end.get('pending') is not False:
                return eventtime + WATCH_SECONDS
            failure = end.get('failure') or ''
        except Exception as error:
            job, failure = 'inconnu', str(error)
        self._off('impression finie sans fin normale: %s%s'
                  % (job, (', ' + failure) if failure else ''))
        return self.reactor.NEVER

    def _motors(self, name):
        original = self.originals[name]

        def handler(gcmd):
            if self._hold():
                return
            return original(gcmd)
        return handler

    def _hold(self):
        """The M84 of a normal end: keep the motors and the Z, or let it pass."""
        if self.state not in ('waiting', 'in_use'):
            return False
        try:
            end = self._status('kctrl_end')
        except Exception:
            return False
        if not (end.get('phase') == 'finalizing' and end.get('reason') == 'fin'
                and end.get('pending') is True):
            return False
        try:
            kept = self._capture()
        except Exception as error:
            self._off('fin sans Z gardable: %s' % error)
            return False
        self.kept = kept
        self.armed_count += 1
        self._set_state('armed', 'fin normale de ' + str(kept['file']))
        extra = ''
        if not kept['carried']:
            extra = ' ; Z ajuste a %.3f pendant l impression, trop loin du Z du profil, %.3f repris' % (
                kept['end_z'], kept['saved_z'])
        elif abs(kept['end_z'] - kept['saved_z']) > 1e-6:
            extra = ' ; Z ajuste pendant l impression (%.3f) garde' % kept['end_z']
        self._say('Z garde, moteurs laisses sous tension : la prochaine impression ne palpe pas, '
                  'pas de nettoyage de buse%s' % extra)
        return True

    # -- commands -------------------------------------------------------------

    def _enable(self, gcmd):
        if self.state != 'off':
            gcmd.respond_info('K1 Control: Garder le Z deja actif (%s)' % self.state)
            return
        self.kept = None
        self.seen_job = self._job_active()
        if self.seen_job:
            self._set_state('waiting', 'active pendant une impression')
            self._say('Garder le Z active : le Z de l impression en cours sera garde a sa fin')
        else:
            self._set_state('waiting', 'active au repos')
            self._say('Garder le Z active : la prochaine impression palpe encore (buse propre), '
                      'puis son Z est garde pour les suivantes')

    def _disable(self, gcmd):
        if self.state == 'off':
            gcmd.respond_info('K1 Control: Garder le Z deja coupe')
            return
        self.kept = None
        self.seen_job = False
        self._set_state('off', 'coupe a la demande')
        self._tell_filament('Garder le Z coupe a la demande')
        self._display(None)
        gcmd.respond_info('K1 Control: Garder le Z coupe : la prochaine impression palpe, '
                          'nettoyer la buse')

    def cmd_set_pin(self, gcmd):
        value = gcmd.get_float('VALUE', minval=0., maxval=1.)
        if value > 0.:
            self._enable(gcmd)
        else:
            self._disable(gcmd)

    def cmd_mode(self, gcmd):
        enable = gcmd.get_int('ENABLE', None, minval=0, maxval=1)
        if enable is None:
            gcmd.respond_info('K1 Control: Garder le Z %s (%s)%s' % (
                self.state, self.note,
                (', Z %.3f du profil %s' % (self.kept['z'], self.kept['profile']))
                if self.kept else ''))
        elif enable:
            self._enable(gcmd)
        else:
            self._disable(gcmd)

    def cmd_begin(self, gcmd):
        """Early in START_PRINT, before anything heats: the path the template took."""
        path = gcmd.get('PATH', 'probe')
        if self.state == 'off':
            if path == 'kept':
                raise gcmd.error('K1 Control: depart sans palpage demande mais aucun Z garde')
            return
        if self.state == 'in_use':
            self._off('impression precedente sans fin connue')
            raise gcmd.error('K1 Control: Garder le Z coupe, l impression precedente ne s est pas '
                             'terminee normalement ; nettoyer la buse puis relancer')
        if self.state == 'waiting':
            if path != 'probe':
                raise gcmd.error('K1 Control: aucun Z garde, ce depart doit palper')
            self.seen_job = True
            self._say('Garder le Z : ce depart palpe (buse propre requise), son Z sera garde a la fin')
            return
        # armed
        if path != 'kept':
            self._off('depart prepare sans le Z garde')
            raise gcmd.error('K1 Control: Garder le Z coupe, depart incoherent ; relancer')
        try:
            self._reference()
        except Exception as error:
            self._off('Z garde perdu: %s' % error)
            raise gcmd.error('K1 Control: Z garde perdu (%s) ; nettoyer la buse puis relancer'
                             % error)
        self._say('Garder le Z : depart sans palpage, Z %.3f garde de %s'
                  % (self.kept['z'], self.kept['file']), display=False)

    def cmd_use(self, gcmd):
        """At the start's reference step: X and Y homed again, Z kept."""
        try:
            if self.state != 'armed' or not self.kept:
                raise Refused('aucun Z garde')
            start = self.printer.lookup_object('kctrl_start')
            if self._status('kctrl_start').get('phase') != 'planned':
                raise Refused('depart non prepare')
            self._reference()
            self.gcode.run_script_from_command('G28 X Y')
            self.printer.lookup_object('toolhead').wait_moves()
            self._reference()
            start.adopt_kept_reference()
        except Exception as error:
            self._off('depart sans palpage refuse: %s' % error)
            try:
                self.printer.lookup_object('heaters').turn_off_all_heaters()
            except Exception:
                pass
            raise gcmd.error('K1 Control: depart sans palpage refuse (%s), chauffes coupees ; '
                             'nettoyer la buse puis relancer' % error)
        self.used_count += 1
        self.seen_job = True
        self._set_state('in_use', 'depart sans palpage de ' + str(self._status('print_stats').get('filename')))
        self._display('Garder le Z : impression partie du Z garde, il sera garde a nouveau a la fin')
        gcmd.respond_info('K1 Control: X et Y refaits, Z garde (%.3f), plateau non palpe'
                          % self.kept['z'])

    # -- the bed of a start from a kept Z ---------------------------------------

    def _soak_update(self, eventtime):
        """When the bed first held its soak target; never raises."""
        soak = self.soak
        if soak is None or soak.get('stopped'):
            return
        try:
            if self._status('print_stats').get('state') != 'printing':
                soak['stopped'] = 'impression arretee'
                return
            bed = self._status('heater_bed')
            target, temperature = bed.get('target'), bed.get('temperature')
        except Exception as error:
            soak['stopped'] = str(error)
            return
        if target != soak['target']:
            soak['stopped'] = 'consigne du plateau changee (%s C)' % target
            return
        if type(temperature) not in (int, float) or not math.isfinite(temperature):
            soak['reached'] = None
            return
        if temperature >= soak['target'] - SOAK_REACHED:
            if soak['reached'] is None:
                soak['reached'] = eventtime
        elif temperature < soak['target'] - SOAK_LOST:
            soak['reached'] = None

    def cmd_soak_arm(self, gcmd):
        target = gcmd.get_float('TARGET', minval=1., maxval=130.)
        now = self.reactor.monotonic()
        self.soak = {'target': target, 'reached': None, 'armed': now, 'stopped': ''}
        self._soak_update(now)
        self._schedule()

    def cmd_soak(self, gcmd):
        """Hold the start until the bed has held its target for bed_soak s."""
        target = gcmd.get_float('TARGET', minval=1., maxval=130.)
        seconds = gcmd.get_float('SECONDS', self.bed_soak, minval=20., maxval=600.)
        # KEEP=1: a start without purge waits in the bin, and START_PRINT asks
        # again before its prime line. The count goes on, nothing waits twice.
        keep = gcmd.get_int('KEEP', 0, minval=0, maxval=1)
        now = self.reactor.monotonic()
        if self.soak is None or self.soak['target'] != target or self.soak.get('stopped'):
            # Not armed for this target: count from now on, never from a guess.
            self.soak = {'target': target, 'reached': None, 'armed': now, 'stopped': ''}
            self._schedule()
        soak = self.soak
        self.printer.lookup_object('toolhead').wait_moves()
        deadline = now + SOAK_TIMEOUT
        told = False
        try:
            while True:
                now = self.reactor.monotonic()
                self._soak_update(now)
                if soak.get('stopped'):
                    raise Refused(soak['stopped'])
                if self.printer.is_shutdown():
                    raise Refused('Klipper arrete')
                if soak['reached'] is not None and now - soak['reached'] >= seconds:
                    break
                if now >= deadline:
                    raise Refused('plateau pas a %g C en %d s' % (target, SOAK_TIMEOUT))
                if not told:
                    told = True
                    if soak['reached'] is None:
                        gcmd.respond_info('K1 Control: plateau en chauffe vers %g C, premiere '
                                          'couche %d s apres la consigne atteinte' % (target, seconds))
                    else:
                        gcmd.respond_info('K1 Control: plateau a %g C depuis %d s, encore %d s '
                                          'avant la premiere couche'
                                          % (target, now - soak['reached'],
                                             seconds - (now - soak['reached']) + .999))
                self.reactor.pause(now + SOAK_POLL)
        except Exception as error:
            self.soak = None
            self._schedule()
            try:
                self.printer.lookup_object('heaters').turn_off_all_heaters()
            except Exception:
                pass
            raise gcmd.error('K1 Control: attente du plateau interrompue (%s), chauffes coupees'
                             % error)
        held = now - soak['reached']
        if keep:
            gcmd.respond_info('K1 Control: plateau a %g C depuis %d s' % (target, held))
            return
        self.soak = None
        self.soak_count += 1
        self._schedule()
        gcmd.respond_info('K1 Control: plateau a %g C depuis %d s, premiere couche' % (target, held))

    def get_status(self, eventtime=None):
        kept = dict(self.kept) if self.kept else None
        return {'value': 0. if self.state == 'off' else 1., 'state': self.state,
                'note': self.note, 'kept': kept,
                'next_start': {'off': 'palpe', 'waiting': 'palpe',
                               'armed': 'sans palpage', 'in_use': 'en cours'}[self.state],
                'armed_count': self.armed_count, 'used_count': self.used_count,
                'bed_soak': self.bed_soak, 'soaking': dict(self.soak) if self.soak else None,
                'soak_count': self.soak_count,
                'installed': bool(self.originals), 'revision': REVISION}


def load_config(config):
    return ZKeep(config)
