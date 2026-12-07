"""Klipper's tmc_uart.py, as Creality ships it: an unanswered register read.

After an emergency stop the query returns None, reg_read raises TypeError in a
timer, and klippy exits for good: no FIRMWARE_RESTART, "printer unreachable".
Raise the command error the callers already expect instead (ADR-082).
"""

BEFORE_SHA256 = '16656e31a55252455326ebb6fb67dc06db4e93e5576da0e9ad3856472e494bbf'
BEFORE = b"""        params = self.tmcuart_send_cmd.send([self.oid, msg, 10])
        return self._decode_read(reg, params['read'])
"""
AFTER = b"""        params = self.tmcuart_send_cmd.send([self.oid, msg, 10])
        if params is None:
            # K1 Control, ADR-082: no answer (shutdown), not a crash
            raise self.mcu.get_printer().command_error(
                "No answer to tmc uart register read")
        return self._decode_read(reg, params['read'])
"""


def patch(data):
    if data.count(BEFORE) != 1:
        raise ValueError('tmc_uart.py is not the known source')
    return data.replace(BEFORE, AFTER)
