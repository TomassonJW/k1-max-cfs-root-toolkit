# relay-grip-v3

ADR-086, document 118. **Posé le 17 décembre 2026 à 00:58.** Se pose par-dessus `bin-front-guard-v1`.

| Fichier | Remplace celui de | Change |
| --- | --- | --- |
| `kctrl_start.py` | `bin-front-guard-v1` | filament non accroché représenté, température du fichier, « Réessayer » |
| `k1-control-owned-start-print-v2.cfg` | `retained-start-v1` | décalages X et Y remis à zéro au départ ; modifié sur place, pas recopié ici (il contient l'adresse de l'imprimante) |

`deploy.py check`, `install`, `validate`, `rollback`. Après une modification :
`deploy.py manifest`. Au repos seulement : l'installeur refuse une impression, une
pause, une chauffe ou une tête dans le bac, et remet les anciens fichiers au moindre écart.

Validation : `kctrl_start.revision` vaut `relay-grip-v3`,
`kctrl_purge_guard.front_revision` reste `bin-front-guard-v1`.
Sauvegarde : `/usr/data/k1-control-v1/backups/relay-grip-v3`.

Après cette pose, le `rollback` de `bin-front-guard-v1` refuse : faire d'abord celui-ci.

Tests : `tests/test_relay_grip_v3.py`, `tests/test_relay_grip_install.py`.
