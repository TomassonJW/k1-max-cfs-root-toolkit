"""Garder le filament (ADR-089, document 121), Thomas, 17 December 2026.

Several parts printed one after the other from the same spool: a normal end
cuts and rewinds the filament, then the next start loads it again. With this
switch on, a normal end keeps the filament in the head instead, uncut, the way
a cancellation already does (ADR-074). The next start then purges it without
loading (its retained branch); a start that asks for another slot cuts and
loads as for any colour change.

Independent of "Garder le Z": either switch works alone or with the other.

This module only holds the choice. The owned end (kctrl_end) reads wanted()
on a normal end, with filament in the head and its CFS route resolved, and
reports back with kept(). Cancellations already keep the filament, switch or
not. The switch is never saved: Klipper starts with it off.

The switch is an output_pin without a pin, `output_pin garder_le_filament`,
which Mainsail 2.18 draws in its Miscellaneous panel; its SET_PIN only
changes this choice.
"""

import logging

REVISION = 'garder-le-filament-v1'
PIN = 'garder_le_filament'


class FilamentKeep:
    def __init__(self, config):
        self.printer = config.get_printer()
        self.reactor = self.printer.get_reactor()
        self.gcode = self.printer.lookup_object('gcode')
        self.state = 'off'
        self.note = 'coupe au demarrage de Klipper'
        self.kept_count = 0
        self.last = None
        self.message = None
        self.printer.add_object('output_pin ' + PIN, self)
        self.gcode.register_mux_command(
            'SET_PIN', 'PIN', PIN, self.cmd_set_pin,
            desc='Garder le filament en tete a la fin (1) ou le rembobiner (0)')
        self.gcode.register_command(
            'KCTRL_FILAMENT_KEEP', self.cmd_mode,
            desc='Garder le filament: ENABLE=1 ou 0, sans parametre l etat')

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
        logging.info('kctrl_filament_keep: %s (%s)', state, note)

    # -- what the owned end asks ----------------------------------------------

    def wanted(self):
        return self.state == 'on'

    def kept(self, route, filename):
        self.kept_count += 1
        self.last = {'slot': route, 'file': filename}
        self._set('on', 'fin de %s, %s garde en tete' % (filename, route))
        self._display('Garder le filament : %s garde en tete ; une impression sur %s purge '
                      'sans recharger, une autre couleur coupe et recharge' % (route, route))

    # -- commands -------------------------------------------------------------

    def _enable(self, gcmd):
        if self.state == 'on':
            gcmd.respond_info('K1 Control: Garder le filament deja actif')
            return
        self._set('on', 'active')
        text = ('Garder le filament active : a la fin normale de chaque impression, le filament '
                'reste en tete, sans coupe ni rembobinage')
        gcmd.respond_info('K1 Control: ' + text)
        self._display(text)

    def _disable(self, gcmd):
        if self.state == 'off':
            gcmd.respond_info('K1 Control: Garder le filament deja coupe')
            return
        self._set('off', 'coupe a la demande')
        self._display(None)
        gcmd.respond_info('K1 Control: Garder le filament coupe : la prochaine fin coupe et '
                          'rembobine le filament')

    def cmd_set_pin(self, gcmd):
        value = gcmd.get_float('VALUE', minval=0., maxval=1.)
        if value > 0.:
            self._enable(gcmd)
        else:
            self._disable(gcmd)

    def cmd_mode(self, gcmd):
        enable = gcmd.get_int('ENABLE', None, minval=0, maxval=1)
        if enable is None:
            gcmd.respond_info('K1 Control: Garder le filament %s (%s)' % (self.state, self.note))
        elif enable:
            self._enable(gcmd)
        else:
            self._disable(gcmd)

    def get_status(self, eventtime=None):
        return {'value': 1. if self.state == 'on' else 0., 'state': self.state,
                'note': self.note, 'kept_count': self.kept_count,
                'last': dict(self.last) if self.last else None,
                'installed': True, 'revision': REVISION}


def load_config(config):
    return FilamentKeep(config)
