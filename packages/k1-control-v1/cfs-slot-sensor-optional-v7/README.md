# cfs-slot-sensor-optional-v7

ADR-083, document 113. Remplace seulement le `kctrl_end.py` de
`end-false-runout-v6` ; `serial_485.py` et `tmc_uart.py` de la V6 restent en
place. Posé au repos le 7 décembre 2026.

Validation : `kctrl_end.revision` = `cfs-slot-sensor-optional-v7`, `shield` =
`bus+flush`, puis `KCTRL_CFS_SENSORS` (lecture seule) répond pour chaque CFS.

Retour arrière, au repos et Klipper arrêté : remettre
`/usr/data/k1-control-v1/backups/cfs-slot-sensor-optional-v7/kctrl_end.py.v6`.
