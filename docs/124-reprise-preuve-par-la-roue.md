# 124 - Reprise : la roue du CFS prouve que le filament sort

Suite du relais raté du 20 décembre 2026. Paquet `reprise-preuve-roue-v1`, ADR-091.
État : posé le 20 décembre 2026 vers 10:20, imprimante au repos.

## La nuit du 20 décembre

| Heure | Fait | Source |
| --- | --- | --- |
| 02:16:57 | fin de T1A, pause | journal |
| 02:18 à 02:19:30 | trois purges du firmware de 140 mm, roue immobile (0,0 mm) | journal |
| 02:19:35 | `key845`, buse bouchée ; filament vu en tête | journal |
| avant 02:24:43 | biseau refait | Thomas |
| 02:24:43 | Reprendre : sept poussées, tampon « au milieu » sept fois | journal |
| 02:25:59 | « filament repris au bac, impression relancée », rien ne sort | journal, Thomas |
| 02:26:04 | pause, filament remis à la main | journal, Thomas |
| 02:28:57 | reprise ; l'impression finit à 05:50 | journal |

## Ce que voit Thomas

- Filament non avalé : l'impression **reste en pause** et l'écran dit de recouper le bout
  en biais, de le renfoncer et d'appuyer sur Reprendre. On peut réessayer autant de fois
  que nécessaire.
- Filament avalé : rien ne change, même purge, à une lecture près par poussée.
- `kctrl_start.wheel` donne la dernière mesure : case, millimètres poussés et mesurés.

## Preuves

- Roue relevée dans les journaux du 15 au 20 décembre : 124 à 149 mm par purge de 140 mm
  réussie, 0,0 mm les trois fois où la buse était bouchée.
- Signature, trame et retour de la lecture vérifiés avec le module du firmware et un faux
  CFS, sans envoi.
- 619 tests : tous ceux de départ, de relais et de reprise rejoués, la nuit du 20
  décembre reproduite sur l'ancien module (il repart à vide) et refusée par le nouveau,
  buse à moitié bouchée, tampon plein au départ, roue muette ou remise à zéro.

- Après la pose : `INSTALLED` puis `VALIDATED`, deux CFS connectés, chauffes à zéro, Z
  0,110 toujours enregistré à 55 °C. Roue lue une fois sur chaque CFS par la commande du
  firmware, sans mouvement : valeurs lisibles et publiées. Pas encore vu : une purge
  jugée par la roue.

## Pose

Au repos, redémarre Klipper : un Z gardé serait perdu, l'installeur refuse dans ce cas.
Dans `packages/k1-control-v1/reprise-preuve-roue-v1` : `deploy.py check`, `install`,
`validate`, `rollback`. À la première purge, relire `kctrl_start.wheel`.
