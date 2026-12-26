# 127 - Le décompte apprend des bobines finies

Demande de Thomas du 26 décembre 2026 : ne plus avoir à peser ; comparer plutôt, à chaque
bobine qui arrive au bout, ce qui a été compté avec le poids attendu, environ 1 kg.
État : **posé le 26 décembre 2026 à 16:32**, machine au repos, sans redémarrage de Klipper.
Reste à voir une vraie bobine finir seule. Suite des documents
[102](102-gestion-des-bobines-plan-v1.md) et [126](126-prevision-des-bobines.md).

## Ce que voit Thomas

- Une bobine vidée pendant une impression et relayée passe seule en « Terminée » à la fin de
  l'impression, une fois ses derniers grammes comptés. Son emplacement attend la suivante.
- Le reste des autres bobines du même filament est corrigé par les bobines déjà finies.
- La fenêtre dit « Décompte vérifié sur 7 bobines finies ». La pesée reste possible, elle
  n'est plus demandée.

## La correction

Une bobine neuve usée jusqu'au bout a été comptée pour son poids nominal multiplié par un
facteur. Le facteur retenu est la **médiane** des bobines finies du même filament ; le reste
devient : poids de départ moins décompte divisé par ce facteur. Une bobine pleine reste donc
à 100 %.

Compte seulement une bobine « Terminée », partie neuve, comptée entre 90 % et 115 % de son
poids nominal. Une bobine archivée à moitié ne dit rien. Sous trois bobines finies du même
filament, rien n'est corrigé.

Sept bobines du même PLA donnent 1009 à 1091 g comptés pour 1000 g, médiane 1021 g : le
décompte compte environ 2 % de trop, si ces bobines pesaient bien leur poids nominal.
Rien n'est enregistré : le facteur se recalcule à la lecture, sans migration, et suit une
bobine supprimée ou remise en stock.

## Quand une bobine est dite finie

Il faut les trois, sinon rien n'est deviné et la bobine s'archive à la main comme avant :

1. l'impression a quitté son emplacement pour un autre ;
2. le CFS lit cet emplacement vide à ce moment-là, ou dans les 120 s ;
3. le décompte la dit presque au bout, à 10 % près de son poids nominal.

Un changement de couleur laisse l'emplacement plein. Un emplacement repris par la même
impression n'est pas tenu pour vide. La bibliothèque ne se réécrit toujours pas pendant une
impression.

## Limites

- La preuve est gardée en mémoire : si le service redémarre en pleine impression, la bobine
  finie s'archive à la main.
- Pendant une impression, la consommation en direct n'est pas corrigée : l'écart, 2 % de ce
  qui est imprimé, se résorbe à la fin.
- Le moment où le CFS lit l'emplacement vide est déduit des relais passés, pas encore observé
  seconde par seconde.

## Pose et retour

`packages/k1-control-v1/spool-manager-install-v1/pose-apprentissage-fin-de-bobine.sh` :
cinq fichiers, empreintes vérifiées avant et après, repos relu juste avant, seul le Moonraker
de K1 Control redémarre. `POSE_OK`, aucun composant en échec, Klipper prêt. Copie d'avant,
bibliothèque comprise : `backups/bobines-apprentissage-v1/old` ; la remettre au repos suffit
au retour arrière.

Essais : modèle, composant contre un faux Moonraker (relais, changement de couleur, bobine
remplacée avant la fin, emplacement repris) et page.
