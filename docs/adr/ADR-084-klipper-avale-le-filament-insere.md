# ADR-084 - Klipper avale lui-même le filament inséré

Date : 7 décembre 2026. Statut : posé, insertion réelle pas encore vue.

## Contexte

La carte CFS signale l'insertion mais ne lance plus son moteur. La commande
stock de préchargement marche. Thomas veut un CFS autonome, sans commande.

## Décision

À l'insertion signalée par le CFS, Klipper attend 5 s puis lance le
préchargement stock de cette case. Il s'abstient si la carte le fait déjà, en
impression, en pause, pendant une fin, tête chargée, route engagée, tube non
lu vide, ou case lue vide. Une sortie de moins de 6 s est un clignotement de
capteur ; une case n'est relancée qu'après 120 s.

## Conséquences

Une case dont le capteur est mort (A) reste hors service : rien ne signale
l'insertion, et la carte refuse de tourner. Le préchargement occupe Klipper
environ 35 s.
