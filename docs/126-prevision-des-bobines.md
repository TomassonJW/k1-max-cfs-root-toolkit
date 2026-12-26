# 126 - Prévision des bobines pendant l'impression

Demande de Thomas du 26 décembre 2026 : voir aussi, d'une autre couleur, ce que
l'impression en cours va encore prendre sur la bobine, l'effet sur l'autre bobine si un
relais automatique est prévu, et le total de filament.
État : construit et essayé hors imprimante le 26 décembre 2026. **Pas encore posé** : une
impression tournait. Suite du [document 123](123-reste-des-bobines-en-direct.md).

## Ce que voit Thomas

Fenêtre Bobines de Mainsail, pendant n'importe quelle impression, recalculé en direct :

- jauge à trois zones : vert, ce qui restera à la fin ; violet, ce que l'impression va
  encore prendre ; hachuré bleu, ce qu'elle a déjà pris ;
- par bobine : consommé, reste estimé, encore à prendre, à la fin (« vide » s'il n'y en a
  pas assez) ;
- bilan de l'impression : « Prévu, consommé, encore » ;
- bobine trop courte : la bobine jumelle apparaît avec « prendra le relais » et sa part,
  ou une alerte « il manquera ~X g » et sa raison ;
- fichier multicolore : chaque filament est suivi sur sa bobine.

La fenêtre de départ donne la même prévision **avant** de lancer, dès qu'un filament est
raccordé à une bobine.

## Règles du calcul

Un seul module, `forecast.js`, sans réseau ni écran, sert les deux fenêtres.

- Total : ce que le trancheur annonce pour chaque filament. Reste à prendre : ce total
  moins ce que l'extrudeur a réellement poussé (compteur du document 102).
- Relais : la règle du CFS, même matière et même couleur, et `auto_refill` allumé. État du
  relais inconnu : « relais possible, à vérifier ». Plusieurs jumelles : ordre des noms.
- Une jumelle qui imprime déjà un autre filament garde d'abord sa propre part.
- Reste d'une bobine inconnu : fin inconnue, jamais un chiffre inventé.
- Hors impression, ou fichier sans chiffres du trancheur : pas de prévision.

Limite, écrite dans la fenêtre : les purges à venir du CFS ne sont pas dans les chiffres
du trancheur. Tout est donc marqué « ~ ».

## Écart trouvé en route

La K1 porte `bobines.js` et `logic.js` de `resilience-v2` (15 novembre), plus récents que
ceux de `spool-choice-gate-v1`. Les poser depuis ce dossier aurait retiré « une fin ratée
ne bloque plus ». Les deux versions sont fusionnées ici : ce dossier redevient la source
de la page.

## Preuves

- 136 tests JavaScript et les tests Python touchés sont verts. La suite complète garde deux
  échecs locaux, identiques sur `main` et sans rapport (`test_unload_requires_head_sensor_to_clear`,
  `test_all_canonical_scenarios_are_implemented_once`).
- Labo, vrai composant sur fausse K1 : relais, manque, multicolore, fenêtre de départ, en
  écran large et étroit.
- Données lues sur la K1 pendant une vraie impression, sans rien écrire : 185 g prévus,
  115 consommés, 68 à venir, fin de bobine à environ 273 g, aucun relais.
- Pose essayée sur un faux dossier : refusée pendant une impression, retour arrière exact
  après une panne au milieu, réussie au repos, refusée une seconde fois.

## Pose

`spool-manager-install-v1/pose-prevision-bobines.sh`, **au repos seulement** : copier les
cinq fichiers dans `backups/bobines-prevision-v1/new`, puis lancer. Quatre fichiers
remplacés, un ajouté (`forecast.js`, droits 644), aucun redémarrage : Z et filament gardés
ne sont pas perdus. Recharger Mainsail. Retour arrière : recopier `old/` et supprimer
`forecast.js`.
