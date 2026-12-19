# 122 - Repartir sans purge

Paquet : `packages/k1-control-v1/sans-purge-v1`. Décision : ADR-090.
État : posé le 19 décembre 2026 à 21:46, au repos, `INSTALLED` puis `VALIDATED`.

## Ce que voit Thomas

Panneau **Divers** de Mainsail, trois interrupteurs qui s'allument dans l'ordre :

1. **Garder Le Z** : le départ suivant ne palpe pas ;
2. **Garder Le Filament** : la fin ne coupe pas et ne rembobine pas ;
3. **Sans Purge** : le départ suivant sur la même bobine ne purge pas.

Allumer le 2 sans le 1, ou le 3 sans le 2, est refusé : l'interrupteur retombe et
le message en haut de Mainsail dit lequel allumer d'abord. Couper l'un coupe les
suivants. Une annulation ou un Z perdu coupe les trois.

| Départ suivant | Ce qui se passe, les trois allumés |
| --- | --- |
| même bobine, après une fin normale | ni palpage, ni purge : ligne d'amorce puis impression |
| autre bobine | coupe, rembobine, charge et purge comme un changement de couleur |
| première impression, après annulation ou redémarrage | palpage, buse à nettoyer, purge |
| doute (filament manipulé, extrudeur bougé à la main) | purge habituelle, raison dans la console |

## Pourquoi la tête passe encore au bac

La buse chauffe au-dessus du bac et y attend le plateau : ce qui goutte n'arrive
pas sur le plateau. Rien n'est purgé. La tête rend seulement les 3 mm que la fin a
repris, fait ses trois allers-retours, puis va tracer la ligne d'amorce.

Économie par départ : 140 mm de filament, environ 0,4 g de PLA, et le temps de les
pousser.

## À relire sur la machine

`kctrl_filament_keep` : `no_purge`, `ticket`, `skipped_count`, `note`.
`kctrl_start` : `no_purge` vrai pour un départ qui n'a pas purgé.

## Preuves

- Suite complète du dépôt : 8105 tests verts.
- 607 tests du paquet : tous les départs en service, tout « Garder le Z » et
  l'attente du plateau rejoués sur les nouveaux modules ; chaîne des trois
  interrupteurs ; ticket ; départ sans purge et chacun de ses refus.
- `deploy.py check` sur la machine pendant une impression : fichiers en service
  identiques aux versions attendues, modules compilés par le Python de Klipper.

## Pas encore vu sur la machine

- Un départ sans purge, et le début de sa ligne d'amorce.
- La tenue de l'alimentation CFS après un tel départ.
- L'interrupteur refusé qui retombe dans Mainsail.

Pose et retour arrière, au repos et sans Z gardé : `deploy.py install`,
`deploy.py validate`, `deploy.py rollback` dans le dossier du paquet. La pose perd
le Z : le premier départ suivant palpe, buse nettoyée à la main.
