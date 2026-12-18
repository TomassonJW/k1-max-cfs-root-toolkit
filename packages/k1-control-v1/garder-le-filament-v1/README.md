# garder-le-filament-v1

ADR-089, document 121. **Posé le 18 décembre 2026 à 09:01.** Se pose par-dessus `garder-le-z-v1`.

| Fichier | Remplace celui de | Change |
| --- | --- | --- |
| `kctrl_filament_keep.py` | (nouveau) | interrupteur « Garder Le Filament » |
| `kctrl_end.py` | `cfs-unstable-slot-v9` | fin normale sans coupe ni rembobinage quand il est allumé |
| `kctrl_z_keep.py` | `garder-le-z-v1` | plateau compté à sa consigne, 25 s avant le trait d'amorce |
| `k1-control-owned-start-print-v2.cfg` | `garder-le-z-v1` | départ sur Z gardé : plateau sans attente, attente avant le trait ; section `[kctrl_filament_keep]` ; modifié sur place (il contient l'adresse de l'imprimante) |

`deploy.py check`, `install`, `validate`, `rollback`. Après une modification :
`deploy.py manifest`. L'installeur refuse une imprimante occupée et un Z gardé
(le redémarrage de Klipper le perdrait).
