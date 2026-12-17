# garder-le-z-v1

ADR-088, document 120. **Posé le 17 décembre 2026 à 19:00.** Se pose par-dessus `relay-grip-v3`.

| Fichier | Remplace celui de | Change |
| --- | --- | --- |
| `kctrl_z_keep.py` | (nouveau) | interrupteur « Garder Le Z », fin sans `M84`, surveillance |
| `kctrl_start.py` | `relay-grip-v3` | Z gardé compté comme référence du départ |
| `k1-control-owned-start-print-v2.cfg` | `relay-grip-v3` | `START_PRINT` : `G28 X Y` sans palpage quand un Z est gardé ; section `[kctrl_z_keep]` ; modifié sur place (il contient l'adresse de l'imprimante) |

`deploy.py check`, `install`, `validate`, `rollback`. Après une modification :
`deploy.py manifest`. Au repos seulement : l'installeur refuse une impression, une
pause, une chauffe ou une tête dans le bac, et remet les anciens fichiers au moindre
écart (le nouveau module est alors retiré).

Validation : `kctrl_start.revision` et `kctrl_z_keep.revision` valent
`garder-le-z-v1`, `kctrl_purge_guard.front_revision` reste `bin-front-guard-v1`.
Sauvegarde : `/usr/data/k1-control-v1/backups/garder-le-z-v1`.

Après cette pose, le `rollback` de `relay-grip-v3` refuse : faire d'abord celui-ci.

Tests : `tests/test_garder_le_z_v1.py`.
