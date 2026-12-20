"""Garder le filament and Sans purge (ADR-089, 090, 092), Thomas, December 2026.

Several parts printed one after the other from the same spool. Two switches of
the Mainsail Miscellaneous panel, each one step further than the one before:

    Garder le Z  ->  Garder le filament  ->  Sans purge

- Garder le filament: a normal end keeps the filament in the head, uncut, the
  way a cancellation already does (ADR-074). The next start on the same slot
  does not load; a start on another slot cuts and loads as usual.
- Sans purge: that next start does not purge either. It only gives back what
  the end pulled, and the prime line clears the tip.

A start that probes needs a nozzle cleaned by hand, so neither makes sense
without Garder le Z. Switching one on switches on the ones before it, the way
their own switch does (ADR-092); switching one off, or losing the Z, switches
off the ones after it (z_off, called by kctrl_z_keep).

This module only holds the choices and one ticket. The owned end (kctrl_end)
asks wanted() right before it keeps the filament and reports back with kept().
The ticket then says which slot is in the head, where the extruder stood and
how much the end pulled. The next start takes it once (take_ticket) and proves
the rest itself; any doubt purges. Nothing is saved: Klipper starts with both
switches off.

Each switch is an output_pin without a pin, which Mainsail 2.18 draws; its
SET_PIN only changes the choice.
"""

import logging
import math

REVISION = 'interrupteurs-en-chaine-v1'
PIN = 'garder_le_filament'
PURGE_PIN = 'sans_purge'
# The stock END_PRINT_POINT pulls 3 mm. More than this is not that pull.
PULL_LIMIT = 8.
# A jog of the extruder between two prints: the head is no longer as it ended.
MOVED = .5
# A refused switch publishes its value as on for this long, then off again:
# screens only redraw a value that changed.
REFUSED_SECONDS = 1.


class PurgeSwitch:
    """`output_pin sans_purge`, as Mainsail reads it."""

    def __init__(self, keep):
        self.keep = keep

    def get_status(self, eventtime=None):
        return {'value': self.keep.shown(self.keep.no_purge, 'purge', eventtime)}


class FilamentKeep:
    def __init__(self, config):
        self.printer = config.get_printer()
        self.reactor = self.printer.get_reactor()
        self.gcode = self.printer.lookup_object('gcode')
        self.state = 'off'
        self.note = 'coupe au demarrage de Klipper'
        self.no_purge = False
        self.kept_count = self.skipped_count = 0
        self.last = None
        self.ticket = None
        self.asked_at = None
        self.refused = {}
        self.message = None
        self.printer.add_object('output_pin ' + PIN, self)
        self.printer.add_object('output_pin ' + PURGE_PIN, PurgeSwitch(self))
        self.gcode.register_mux_command(
            'SET_PIN', 'PIN', PIN, self.cmd_set_pin,
            desc='Garder le filament en tete a la fin (1) ou le rembobiner (0)')
        self.gcode.register_mux_command(
            'SET_PIN', 'PIN', PURGE_PIN, self.cmd_set_purge,
            desc='Repartir sans purge sur le filament garde (1) ou purger (0)')
        self.gcode.register_command(
            'KCTRL_FILAMENT_KEEP', self.cmd_mode,
            desc='Garder le filament: ENABLE=1 ou 0, sans parametre l etat')
        self.gcode.register_command(
            'KCTRL_NO_PURGE', self.cmd_purge_mode,
            desc='Sans purge: ENABLE=1 ou 0, sans parametre l etat')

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

    def _set(self, state, note):
        self.state, self.note = state, note
        logging.info('kctrl_filament_keep: %s (%s) no_purge=%s', state, note, self.no_purge)

    def _z_on(self):
        try:
            keep = self.printer.lookup_object('kctrl_z_keep')
            return keep.get_status(self.reactor.monotonic()).get('state') in (
                'waiting', 'armed', 'in_use')
        except Exception:
            return False

    def _extruder(self):
        """Where the extruder stands, None when that cannot be read."""
        try:
            position = self.printer.lookup_object('toolhead').get_position()[3]
        except Exception:
            return None
        if type(position) not in (int, float) or not math.isfinite(position):
            return None
        return float(position)

    def _refuse(self, gcmd, key, text):
        self.refused[key] = self.reactor.monotonic() + REFUSED_SECONDS
        gcmd.respond_info('K1 Control: ' + text)
        self._display(text)

    def shown(self, on, key, eventtime=None):
        now = self.reactor.monotonic() if eventtime is None else eventtime
        return 1. if on or now < self.refused.get(key, 0.) else 0.

    # -- what the owned end asks ----------------------------------------------

    def wanted(self):
        """Asked once by a normal end, right before it keeps the filament."""
        if self.state != 'on':
            self.asked_at = None
            return False
        self.asked_at = self._extruder()
        return True

    def kept(self, route, filename):
        self.kept_count += 1
        self.last = {'slot': route, 'file': filename}
        self.ticket = None
        before, now = self.asked_at, self._extruder()
        self.asked_at = None
        if self.state != 'on':
            # The Z was lost inside this very end: its message stays.
            self.note = 'fin de %s, %s garde en tete, Z perdu' % (filename, route)
            return
        pulled = None if before is None or now is None else before - now
        if pulled is not None and -.001 <= pulled <= PULL_LIMIT:
            self.ticket = {'slot': route, 'file': filename, 'extruder': now,
                           'pulled': max(0., pulled)}
        self._set('on', 'fin de %s, %s garde en tete' % (filename, route))
        self._display(
            'Garder le filament : %s garde en tete ; une impression sur %s repart %s, '
            'une autre couleur coupe et recharge'
            % (route, route, 'sans purge' if self.no_purge and self.ticket
               else 'par une purge, sans recharger'))

    # -- what the owned start asks --------------------------------------------

    def take_ticket(self, slot, extruder):
        """(ticket, '') to skip the purge of this start, else (None, why)."""
        ticket, self.ticket = self.ticket, None
        if not self.no_purge:
            return None, ''
        if ticket is None:
            return None, 'pas de fin gardee juste avant'
        if ticket['slot'] != slot:
            return None, 'une autre bobine est demandee'
        if (type(extruder) not in (int, float) or not math.isfinite(extruder)
                or abs(extruder - ticket['extruder']) > MOVED):
            return None, 'l extrudeur a bouge depuis la derniere fin'
        return ticket, ''

    def purge_skipped(self, slot):
        self.skipped_count += 1
        self.note = 'depart sans purge sur ' + slot

    def z_off(self, reason):
        """Garder le Z went off: the next start probes, so these two go too."""
        self.ticket = None
        if self.state == 'off':
            return
        purge, self.no_purge = self.no_purge, False
        self._set('off', 'Garder le Z coupe (%s)' % reason)
        try:
            self.gcode.respond_info(
                'K1 Control: Garder le filament%s coupe avec Garder le Z'
                % (' et Sans purge' if purge else ''))
        except Exception:
            logging.exception('kctrl_filament_keep: not told')

    # -- commands -------------------------------------------------------------

    def _z_enable(self, gcmd):
        """Garder le Z on, as if its own switch was pressed. '' when it already
        was, None when it stays off, else what the screen must add."""
        if self._z_on():
            return ''
        try:
            keep = self.printer.lookup_object('kctrl_z_keep')
            keep._enable(gcmd)
            printing = keep._job_active()
        except Exception:
            logging.exception('kctrl_filament_keep: Garder le Z not switched on')
            return None
        if not self._z_on():
            return None
        return ('Garder le Z active aussi' if printing else
                'Garder le Z active aussi, la prochaine impression palpe encore, buse propre')

    def _enable(self, gcmd):
        if self.state == 'on':
            gcmd.respond_info('K1 Control: Garder le filament deja actif')
            return ''
        before = self._z_enable(gcmd)
        if before is None:
            self._refuse(gcmd, 'filament', 'Garder le filament refuse : Garder le Z ne s allume pas')
            return None
        self._set('on', 'active')
        text = ('Garder le filament active : a la fin normale de chaque impression, le filament '
                'reste en tete, sans coupe ni rembobinage')
        gcmd.respond_info('K1 Control: ' + text)
        self._display(text + (' ; ' + before if before else ''))
        return before

    def _disable(self, gcmd):
        if self.state == 'off':
            gcmd.respond_info('K1 Control: Garder le filament deja coupe')
            return
        purge, self.no_purge = self.no_purge, False
        self.ticket = None
        self._set('off', 'coupe a la demande')
        self._display(None)
        gcmd.respond_info('K1 Control: Garder le filament coupe%s : la prochaine fin coupe et '
                          'rembobine le filament' % (', Sans purge aussi' if purge else ''))

    def _purge_enable(self, gcmd):
        if self.no_purge:
            gcmd.respond_info('K1 Control: Sans purge deja actif')
            return
        alone = self.state == 'on'
        before = '' if alone else self._enable(gcmd)
        if self.state != 'on':
            self._refuse(gcmd, 'purge', 'Sans purge refuse : Garder le Z ne s allume pas')
            return
        self.no_purge = True
        logging.info('kctrl_filament_keep: no purge on')
        text = ('Sans purge active : une impression qui repart sur le filament garde fait '
                'seulement son trait d amorce')
        gcmd.respond_info('K1 Control: ' + text)
        if not alone:
            text += ' ; Garder le filament active aussi'
        self._display(text + (' ; ' + before if before else ''))

    def _purge_disable(self, gcmd):
        if not self.no_purge:
            gcmd.respond_info('K1 Control: Sans purge deja coupe')
            return
        self.no_purge = False
        logging.info('kctrl_filament_keep: no purge off')
        self._display(None)
        gcmd.respond_info('K1 Control: Sans purge coupe : le prochain depart purge dans le bac')

    def cmd_set_pin(self, gcmd):
        value = gcmd.get_float('VALUE', minval=0., maxval=1.)
        if value > 0.:
            self._enable(gcmd)
        else:
            self._disable(gcmd)

    def cmd_set_purge(self, gcmd):
        value = gcmd.get_float('VALUE', minval=0., maxval=1.)
        if value > 0.:
            self._purge_enable(gcmd)
        else:
            self._purge_disable(gcmd)

    def cmd_mode(self, gcmd):
        enable = gcmd.get_int('ENABLE', None, minval=0, maxval=1)
        if enable is None:
            gcmd.respond_info('K1 Control: Garder le filament %s (%s)' % (self.state, self.note))
        elif enable:
            self._enable(gcmd)
        else:
            self._disable(gcmd)

    def cmd_purge_mode(self, gcmd):
        enable = gcmd.get_int('ENABLE', None, minval=0, maxval=1)
        if enable is None:
            gcmd.respond_info('K1 Control: Sans purge %s' % ('on' if self.no_purge else 'off'))
        elif enable:
            self._purge_enable(gcmd)
        else:
            self._purge_disable(gcmd)

    def get_status(self, eventtime=None):
        return {'value': self.shown(self.state == 'on', 'filament', eventtime),
                'state': self.state, 'note': self.note, 'kept_count': self.kept_count,
                'last': dict(self.last) if self.last else None,
                'no_purge': self.no_purge, 'skipped_count': self.skipped_count,
                'ticket': dict(self.ticket) if self.ticket else None,
                'installed': True, 'revision': REVISION}


def load_config(config):
    return FilamentKeep(config)
