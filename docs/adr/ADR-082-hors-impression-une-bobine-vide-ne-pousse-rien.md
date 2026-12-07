# ADR-082 - Hors impression, une « bobine vide » du CFS ne pousse rien

Date : 7 décembre 2026. Statut : posé, fin réelle pas encore vue.

## Contexte

Document 112. ADR-076 supposait que l'auto-remplacement coupé empêchait le
vidage stock. C'est faux : même scénario les 31 octobre, 1er novembre et
7 décembre.

## Décision

- Hors impression, fin K1 Control comprise, une réponse d'état CFS `0x50`
  arrive au module stock comme normale, et `BOX_EXTRUSION_ALL_MATERIALS` est
  refusé sans erreur.
- En impression ou en pause, rien ne change : une vraie fin de bobine reste
  traitée.
- `tmc_uart.py` : réponse absente = erreur de commande, pas une `TypeError`.

## Conséquences

La garde à froid et la garde capteur restent derrière, inchangées. Le capteur
CFS reste à réparer : le logiciel évite l'accident, pas la fausse lecture.
