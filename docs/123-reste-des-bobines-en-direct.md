# 123 - Reste des bobines en direct

Demande de Thomas du 20 décembre 2026 : voir pendant l'impression, en mètres et en
grammes, ce qui est consommé et ce qui reste sur la bobine en cours et sur celles déjà
utilisées, sans toucher au décompte de fin.
État : posé le 20 décembre 2026 à 05:55, imprimante au repos, sans redémarrage.

## Ce que voit Thomas

Fenêtre Bobines de Mainsail, mise à jour toutes les 5 s tant qu'elle est ouverte :

- panneau **Cette impression**, en tête pendant une impression : une ligne par bobine
  utilisée depuis le départ, avec consommé, reste estimé et jauge ; la bobine engagée est
  signalée ;
- cartes des emplacements : reste à jour, jauge (vert : ce qui reste ; hachuré bleu : pris
  par cette impression), consommation de l'impression ;
- onglet Stock et fiche d'une bobine : le même reste à jour.

## D'où viennent les chiffres

Pas d'estimation d'après l'avancement du G-code : le compteur du document 102 mesure déjà
ce que l'extrudeur pousse, purges comprises, bobine par bobine. La page retire ce compte
du reste enregistré, avec les mêmes arrondis que la fin d'impression. Le calcul se fait
dans le navigateur : aucune requête, écriture ou charge de plus sur la K1.

La bibliothèque n'est décomptée qu'une fois, à la fin, comme avant. Aucun composant
Python ne change.

## Limite existante, maintenant signalée

Un reste saisi pendant une impression est encore diminué, à la fin, de toute la
consommation de cette impression, y compris celle d'avant la saisie. Ce comportement date
du document 102 et n'est pas modifié ; la fiche conseille d'attendre la fin pour peser.

## Preuves

- 40 tests de la fenêtre, dont 5 nouveaux : addition par bobine, relève d'une bobine à
  l'autre, seuil bas, bobine épuisée, saisie en cours préservée, aucun envoi à la K1.
- Labo, vrai composant sur fausse K1 : 955,39 g affichés pendant l'impression, 955,39 g
  enregistrés après la fin.
- Données réelles lues pendant une impression : 15 241 mm au compteur, 15 241,2 mm selon
  Klipper (`filament_used`).

- Après la pose : les trois fichiers servis par la passerelle ont les empreintes prévues ;
  fenêtre Bobines ouverte dans Mainsail, sept cartes avec reste et jauge. Le panneau
  « Cette impression » n'a pas encore été vu sur la machine : aucune impression depuis.
- Impression finie juste avant (`_LF_Lid_PLA_6h37m.gcode`) : B-013 107,17 g et B-017
  126,32 g, soit 233,49 g pour 233,15 g prévus par le trancheur.

## Pose

`spool-manager-install-v1/pose-reste-en-direct.sh`, au repos : trois fichiers de page,
aucun redémarrage, donc le Z et le filament gardés ne sont pas perdus. Recharger Mainsail
ensuite. Retour arrière : recopier `old/` depuis
`backups/bobines-reste-en-direct-v1`.
