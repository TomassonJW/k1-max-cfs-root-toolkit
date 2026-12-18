# 121 - Garder le filament en tête

Paquet : `packages/k1-control-v1/garder-le-filament-v1`. Décision : ADR-089.
État : posé le 18 décembre 2026 à 09:01, au repos, `INSTALLED` puis `VALIDATED`.
Thomas a choisi de le poser avant le premier enchaînement avec « Garder le Z »
(document 120), pour tester les deux interrupteurs dans le même enchaînement.

## Ce que voit Thomas

Panneau **Divers** de Mainsail : interrupteur **Garder Le Filament**, à côté de
**Garder Le Z**. Les deux sont indépendants et coupés à chaque démarrage de Klipper.

| Garder le filament | Fin normale | Départ suivant, même case | Autre case |
| --- | --- | --- | --- |
| coupé | coupe et rembobine | charge | charge |
| allumé | filament gardé en tête | purge sans recharger | coupe et charge |

Une annulation garde le filament dans les deux cas, comme depuis ADR-074.

## Le plateau d'un départ sur Z gardé

1. Le plateau part en chauffe sans attente.
2. Pendant ce temps : X et Y refaits, maillage, chargement ou purge.
3. Avant le trait d'amorce : le plateau doit tenir sa consigne depuis 25 s.
   Il l'a souvent déjà fait pendant la purge : alors aucune attente.

Un départ qui palpe garde son attente complète avant le contact.

## Fichiers

| Fichier | Remplace | Change |
| --- | --- | --- |
| `kctrl_filament_keep.py` | (nouveau) | l'interrupteur |
| `kctrl_end.py` | `cfs-unstable-slot-v9` | fin normale sans coupe quand l'interrupteur est allumé |
| `kctrl_z_keep.py` | `garder-le-z-v1` | `KCTRL_BED_SOAK_ARM`, `KCTRL_BED_SOAK` |
| `k1-control-owned-start-print-v2.cfg` | `garder-le-z-v1` | plateau sans attente sur Z gardé, attente avant le trait, section `[kctrl_filament_keep]` |

## Preuves

- 319 tests du paquet : toute la fin d'impression en service (v9 jusqu'à v5) et
  tout « Garder le Z » rejoués sur les nouveaux modules ; fin gardée par choix ;
  interrupteur ; attente du plateau sur une horloge simulée ; `START_PRINT`
  rendu par Jinja depuis les octets que l'installeur écrit, sur les deux chemins.
- Suite complète du dépôt : 7670 tests verts.
- `deploy.py check` sur la machine : fichiers en service identiques aux versions
  attendues, retouches uniques, modules compilés par le Python de Klipper.

## Pas encore vu sur la machine

- Une fin normale qui garde le filament, puis la purge du départ suivant.
- Un départ sur Z gardé avec le plateau qui chauffe pendant la purge.
- Un départ sur une autre case après un filament gardé par choix.

Pose et retour arrière, au repos et sans Z gardé : `deploy.py install`,
`deploy.py validate`, `deploy.py rollback` dans le dossier du paquet.
