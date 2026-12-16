# 118 - Relais de bobine : la tête n'accroche pas le filament

## Ce qui s'est passé, nuit du 16 décembre 2026

Impression `Cities-Tile Tray`, pausée à 78,6 %.

| Heure | Fait relevé |
| --- | --- |
| 01:04 | B vide, relais automatique vers T1C |
| 01:12 | chargement d'usine en échec, `key836`, filament vu par le capteur de tête |
| 01:24 - 01:26 | « Réessayer » à l'écran (`BOX_TNN_RETRY_PROCESS`) : même chargement, même échec |
| 01:28 - 01:30 | reprise par purge : 7 poussées, tampon du CFS plein à chaque fois, refus |
| 01:34 | 5 poussées de plus à 220 °C : tampon toujours plein, rien ne sort |
| ensuite | Thomas recoupe le biseau, chauffe et force un peu : le filament passe |
| 01:42 | un seul « Reprendre » : 7 poussées toutes consommées, impression relancée |

Cause, constatée par Thomas : bout mal biseauté, arrêté à l'entrée de la buse.
Le capteur de tête est avant l'entraînement : il dit « présent » sans que le
filament soit pris. Courant extrudeur (0,56 A), mode du CFS et température
étaient bons.

Second défaut : l'impression est repartie à 195 °C au lieu des 200 °C du fichier.
La valeur vient de la mémoire de pause d'usine (`PRINTER_PARAM.hotend_temp`) ;
on ne sait pas ce qui y a écrit 195. Corrigé à la main en moins d'une minute.

## Ce qui change (ADR-086)

1. Après 3 poussées tampon plein : 20 °C de plus (240 au plus), recul de 8 mm,
   nouvel essai. Deux fois au plus, toujours dans le bac. Retour à la température
   de purge avant d'en sortir.
2. La reprise utilise la température vue pendant l'impression de ce fichier, et
   la remet après la macro d'usine.
3. « Réessayer » à l'écran, filament déjà en tête, fait comme « Reprendre ».
4. Si rien n'y fait, le message dit quoi faire : recouper le bout net en biais,
   le renfoncer à fond, appuyer sur Reprendre.

5. `START_PRINT` remet aussi les décalages X et Y à zéro, avant tout mouvement. Un
   décalage oublié décalait la pièce suivante et faisait rater sa fin (document 119).

Pas de nouvelle macro : « Reprendre » est le bouton de reprise propre.

## Limites

- Le recul à chaud n'a jamais été essayé sur la machine. Il peut suffire pour un
  bout qui accroche ; un biseau franchement mauvais demandera encore une main.
- Validation logicielle seule.
- Un décalage X ajouté pendant une impression peut toujours faire rater la fin de
  cette même impression s'il dépasse 0,25 mm : seul le départ suivant est nettoyé.

## Pose

Refait le 16 décembre au soir sur `bin-front-guard-v1` (ADR-087), dont tous les tests
repassent sur ce fichier. Deux fichiers posés ensemble, un seul redémarrage de
Klipper, au repos seulement et après l'accord de Thomas. Voir le README du paquet.

Posé le 17 décembre 2026 à 00:58, au repos, un redémarrage de Klipper, `validate`
conforme. Pas encore vu en vrai : le recul à chaud.
