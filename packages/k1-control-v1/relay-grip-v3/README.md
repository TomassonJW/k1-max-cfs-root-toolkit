# Relais : la tête n'accroche pas le filament (relay-grip-v3)

Statut : **construit et testé hors imprimante, pas encore posé.** ADR-086, document 118.

**Ne pas poser tel quel.** Depuis le 16 décembre, 17:14, le `kctrl_start.py` en
service est celui de `bin-front-guard-v1` (ADR-087) : ce fichier-ci effacerait sa
reprise protégée devant le bac. Reporter d'abord ses changements sur cette version.

Remplace seulement `/usr/share/klipper/klippy/extras/kctrl_start.py`.

- Avant (resilience-v2) : `92c3f0b078b010284517c4cc313fe9ed96fd45eb2b6a93c47ffb598edfec2736`
- Après : `c4cc528bd2fd4caa49588cd492d56bcedf03e05dfe51f5ff37f940d9f5c504a0`

Pose : machine au repos seulement, revérifié juste avant l'arrêt de Klipper ;
sauvegarde dans `/usr/data/k1-control-v1/backups/relay-grip-v3/`, remplacement,
redémarrage, contrôle de `kctrl_start.revision` = `relay-grip-v3` et
`relay.installed` = true. Retour arrière : remettre le fichier sauvegardé.
