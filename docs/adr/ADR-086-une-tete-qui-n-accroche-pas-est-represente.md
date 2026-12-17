# ADR-086 - Un filament que la tête n'accroche pas est représenté

Date : 16 décembre 2026. Contexte et preuves : document 118.

## Décision

Pendant une reprise par purge, trois poussées qui laissent le tampon du CFS plein
déclenchent un recul de 8 mm et un nouvel essai 20 °C plus chaud, deux fois au
plus. La preuve exigée ne change pas : le tampon doit se vider, sinon la pause
est gardée. La température de reprise est celle vue pendant l'impression du même
fichier. « Réessayer » à l'écran prend ce chemin quand le filament est prouvé en
tête ; sinon la commande d'usine reste intacte.

## Conséquences

- Un départ d'impression garde sa purge d'origine : seule la reprise change.
- La reprise peut durer 420 s au lieu de 300 avant abandon.
- Pas de poussée à froid, pas de mouvement nouveau hors du bac.
