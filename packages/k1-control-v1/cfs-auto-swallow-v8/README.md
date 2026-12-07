# cfs-auto-swallow-v8

ADR-084, document 114. Remplace seulement le `kctrl_end.py` de
`cfs-slot-sensor-optional-v7`. Posé au repos le 7 décembre 2026.

Validation : `kctrl_end.revision` = `cfs-auto-swallow-v8.1`, `shield` =
`bus+flush`. `kctrl_end.swallow` garde le dernier résultat.

Retour arrière, au repos et Klipper arrêté : remettre
`/usr/data/k1-control-v1/backups/cfs-auto-swallow-v8/kctrl_end.py.v7`.
