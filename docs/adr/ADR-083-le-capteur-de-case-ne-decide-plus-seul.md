# ADR-083 - Le capteur de case du CFS ne décide plus seul

Date : 7 décembre 2026. Statut : posé, impression réelle pas encore vue.

## Contexte

Demande de Thomas : faire marcher le CFS même quand ses capteurs mentent. Celui
de A est endommagé, celui de B lit vide par moments, filament immobile. Ce jour
(document 112), tube et tête disaient vrai pendant toute l'heure d'alerte.

## Décision

- En impression ou en pause, l'alerte `0x50` est ignorée si la tête voit du
  filament **et** si le tube de la case engagée, relu à cet instant, le voit.
  Le vidage stock est refusé dans le même cas. Au moindre doute, rien ne change.
- À la fin, une case lue vide trois fois garde le filament en tête, sans coupe :
  la carte CFS refuserait le rembobinage (`RETRUDE_ERR4`).

## Conséquences

Exception à ADR-074 : une fin peut garder le filament. Le départ suivant marche
alors sur la même case, et reste refusé sur une autre. Le voyant du CFS peut
rester rouge. Remplace, pour ce cas, « rien ne change en impression » d'ADR-082.
