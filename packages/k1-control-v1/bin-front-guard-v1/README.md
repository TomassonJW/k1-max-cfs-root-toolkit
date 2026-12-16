# bin-front-guard-v1

ADR-087, document 119. Prêt, à poser au repos avec l'accord de Thomas.

| Fichier | Remplace celui de | Change |
| --- | --- | --- |
| `kctrl_start_policy.py` | `retained-start-v1` | plateau jamais remonté devant le bac |
| `kctrl_purge_guard.py` | `cold-push-guard-v1` | un refus en impression garde le plateau chaud |
| `kctrl_start.py` | `resilience-v2` | reprise depuis Y273, remontée bornée |

`deploy.py check`, `install`, `validate`, `rollback`. Après une modification :
`deploy.py manifest`.

Validation : `kctrl_start.revision` et `kctrl_purge_guard.front_revision` valent
`bin-front-guard-v1`. Sauvegarde : `/usr/data/k1-control-v1/backups/bin-front-guard-v1`.

Tests : `tests/test_bin_front_guard_v1.py`, `tests/test_bin_front_guard_install.py`.
