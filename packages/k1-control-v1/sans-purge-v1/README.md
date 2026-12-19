# sans-purge-v1

ADR-090, document 122. **Posé le 19 décembre 2026 à 21:46.** Se pose par-dessus `garder-le-filament-v1`.

| Fichier | Remplace celui de | Change |
| --- | --- | --- |
| `kctrl_filament_keep.py` | `garder-le-filament-v1` | interrupteur « Sans Purge », chaîne des trois interrupteurs, ticket de fin |
| `kctrl_start.py` | `garder-le-z-v1` | départ sans purge quand le ticket et l'état le prouvent |
| `kctrl_z_keep.py` | `garder-le-filament-v1` | coupe les deux autres avec lui ; `KCTRL_BED_SOAK KEEP=1` |

`deploy.py check`, `install`, `validate`, `rollback`. Après une modification :
`deploy.py manifest`. L'installeur refuse une imprimante occupée et un Z gardé
(le redémarrage de Klipper le perdrait).
