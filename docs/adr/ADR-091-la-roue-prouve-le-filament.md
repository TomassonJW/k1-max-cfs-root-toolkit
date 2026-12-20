# ADR-091 - La roue de mesure du CFS prouve que le filament avance

Date : 20 décembre 2026. Statut : posé le 20 décembre 2026 vers 10:20.
Remplace la preuve par le tampon d'ADR-081 et d'ADR-086.

## Contexte

Relais T1A vers T1C dans la nuit du 20 décembre : filament coincé à l'entrée de la buse.
Thomas a refait le biseau et appuyé sur Reprendre ; rien ne sortait, mais la reprise a
annoncé « filament repris » et relancé l'impression. Thomas l'a arrêtée à la main.

La reprise croyait le filament avalé dès que le tampon du CFS n'était pas plein. Or les
sept lectures de cette nuit (« au milieu ») sont identiques à celles des purges réussies
des 16, 18 et 19 décembre. Le tampon ne dit rien de la buse.

Le firmware, lui, avait vu la panne (`key845`) avec la roue de mesure du CFS : pour
140 mm poussés, 124 à 149 mm mesurés sur les chargements réussis du 15 au 18 décembre,
0,0 mm trois fois cette nuit-là.

## Décision

1. Toute purge de K1 Control lit la roue avant la première poussée et après chacune, par
   la lecture du firmware (`communication_measuring_wheel`, action `GET`), sans relance.
2. Le filament est déclaré pris si la roue a compté au moins la moitié de ce qui a été
   poussé. Quand elle a bougé sans atteindre la moitié, quatre poussées de plus au
   maximum : un tampon plein fournit les premières longueurs.
3. À la reprise, trois poussées de suite avec moins de 20 mm mesurés font représenter le
   filament plus chaud, deux fois au plus, comme avant (ADR-086).
4. Sinon l'impression reste en pause et l'écran dit de recouper le bout en biais, de le
   renfoncer et d'appuyer sur Reprendre. Un départ dans le même cas s'arrête.
5. Roue illisible ou sans réponse : refus, jamais de reprise à l'aveugle.

## Limites

- La roue est en amont du tampon : sa réponse par poussée de 20 mm n'a pas encore été
  vue sur la machine, seulement sur 140 mm. Un tampon très long pourrait faire refuser
  une purge correcte ; la marge est de moitié, plus 80 mm. À relire à la première purge.
- Un départ « Sans purge » ne pousse rien, donc ne mesure rien.
- Une buse qui se bouche en pleine impression n'est toujours pas détectée.
