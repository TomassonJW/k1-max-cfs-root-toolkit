# 120 - Garder le Z entre deux impressions

Paquet : `packages/k1-control-v1/garder-le-z-v1`. Décision : ADR-088.
État : posé le 17 décembre à 19:00, au repos après Taluva1. Premier enchaînement pas encore vu.

## Ce que voit Thomas

Panneau **Divers** de Mainsail, à côté de LED : interrupteur **Garder Le Z**.
Le message en haut du panneau d'état dit ce que fera la prochaine impression.

| Interrupteur | Message | Prochaine impression |
| --- | --- | --- |
| éteint | aucun, ou « Garder le Z coupé (raison) » | palpe : buse propre |
| allumé, juste activé | « la prochaine impression palpe encore (buse propre) » | palpe, puis garde son Z |
| allumé, après une fin normale | « Z gardé ... pas de nettoyage de buse » | ne palpe pas |

Usage : nettoyer la buse, allumer, lancer. Ensuite, enchaîner sans nettoyer tant que
l'interrupteur reste allumé. Il s'éteint seul au moindre doute, et à chaque
redémarrage.

## Comment

| Fichier | Rôle |
| --- | --- |
| `kctrl_z_keep.py` (nouveau) | le mode, l'interrupteur, le `M84` de fin sauté, la surveillance |
| `kctrl_start.py` | compte un Z gardé comme référence du départ, en phase préparée seulement ; sans contact, pas de contrôle de température de contact |
| `k1-control-owned-start-print-v2.cfg` | `START_PRINT` : vérification avant chauffe, puis `G28 X Y` à la place du palpage ; section `[kctrl_z_keep]` |

Le `M84` n'est sauté que dans la fin normale de `kctrl_end` (phase `finalizing`,
raison `fin`), axes XYZ référencés, référence du départ jamais perdue, indicateur Z
stock (`xyz_ready.z_ready`) à 1. Sans cet indicateur, le `homing_override` stock
déplacerait le Z par `FORCE_MOVE` avant de refaire X et Y : le départ refuse alors.

État lisible : `printer["kctrl_z_keep"]` (`state`, `note`, `kept`, `next_start`),
console `KCTRL_Z_KEEP`.

## Preuves

- 566 tests du paquet, dont toute la suite de `relay-grip-v3` rejouée sur le nouveau
  module de départ, le mode avec un faux Klipper, et `START_PRINT` rendu par Jinja
  depuis les octets que l'installeur écrit, sur les deux chemins.
- Suite complète du dépôt : 7179 tests verts.
- `deploy.py check` sur la machine : fichiers en service identiques à `relay-grip-v3`,
  retouches uniques, modules compilés par le Python de Klipper.
- Pose : `INSTALLED`, puis `VALIDATED` à part : `kctrl_start` et `kctrl_z_keep` en
  `garder-le-z-v1`, garde du bac inchangée, objet `output_pin garder_le_z` publié,
  mode `off`, chauffes à zéro, deux CFS connectés.

## Pas encore vu sur la machine

- Le rendu de l'interrupteur dans Mainsail (navigateur non approuvé au moment de la pose).
- Une fin qui garde le Z, puis un départ sans palpage, puis sa première couche.
- Si l'écran Creality envoie un `M84` après une fin : le mode se couperait alors
  à chaque fin, avec la raison « moteurs coupés ».

Retour arrière, au repos : `deploy.py rollback` dans le dossier du paquet.
