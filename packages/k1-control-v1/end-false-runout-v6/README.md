# end-false-runout-v6

ADR-082, document 112. Remplace `end-no-stock-flush-v5`. Posé au repos le
7 décembre 2026, Klipper éteint, une seule fois.

| Fichier posé dans `klippy/extras` | Rôle |
| --- | --- |
| `kctrl_end.py` | fin V5 plus le bouclier : fausse « bobine vide » filtrée et vidage stock refusé hors impression |
| `serial_485.py` | `cfs-bus-guard-v1` plus le point de branchement `kctrl_filter` |
| `tmc_uart.py` | fichier constructeur corrigé par `patch_tmc_uart.py` (une condition), jamais copié dans Git |

Validation : `kctrl_end.revision` = `end-false-runout-v6`, `shield` = `bus+flush`.

Retour arrière, au repos et Klipper arrêté : remettre les trois originaux de
`/usr/data/k1-control-v1/backups/end-false-runout-v6/`, relancer Klipper. Ne
jamais retirer `cold-push-guard-v1` avant cette fin.

Les installateurs plus anciens épinglent la fin V5 et refusent au préflight :
à réépingler dans le prochain paquet, jamais à contourner.
