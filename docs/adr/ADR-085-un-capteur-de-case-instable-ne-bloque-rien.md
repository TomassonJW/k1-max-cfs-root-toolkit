# ADR-085 - Un capteur de case instable ne bloque rien

Date : 7 décembre 2026. Statut : prêt, essayé hors imprimante.

## Contexte

Le capteur de B oscille toutes les quelques secondes en impression. La carte
CFS refuse le rembobinage si la case se lit vide à cet instant précis, sans
tourner. Le relais stock lit aussi ces capteurs pour choisir la remplaçante.

## Décision

- Fin : si la case se lit vide, sortir de la pièce et attendre son retour,
  300 s au plus, sinon garder le filament. Après la coupe, attendre de même.
- Rembobinage : le seul refus immédiat `RETRUDE_ERR4` est masqué au module
  stock et redemandé, 4 fois au plus. Toute autre erreur garde son effet.
- Relais : 15 s après `BOX_CHECK_MATERIAL_REFILL`, tête vide, la case épuisée
  se lit vide. Elle ne peut pas se remplacer elle-même.
- Changement de couleur : avant un chargement (`0x10`, étape 0) ou un
  rembobinage (`0x11`), attendre 300 s au plus que la case se lise présente ;
  un `RETRUDE_ERR4` est redemandé. Si l'attente a mangé le recul lent de la tête,
  15 mm de recul à chaud accompagnent le rembobinage (`key849` sinon).
- En impression, une case non engagée qui se lit vide reste présente pour le
  module stock ; le retrait lui est dit après. Tête vide sans pause : changement
  de couleur, l'alerte `0x50` est masquée. Une vraie fin met en pause.
- Avalement : rien, et aucun message, en impression. Plus de 4 insertions en
  10 min : suspendu, dit une fois.

## Conséquences

Exception à « aucune relance d'un effet filament » : ce refus n'a pas d'effet.
Une case qui reste vide plus de cinq minutes garde le filament en tête ; le
départ suivant marche sur la même case seulement.
