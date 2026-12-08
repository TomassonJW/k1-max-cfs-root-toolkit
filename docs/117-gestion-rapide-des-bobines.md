# 117 - Gestion rapide des bobines

Demande de Thomas du 8 décembre 2026 : archiver ou supprimer une ou plusieurs
bobines en un clic confirmé, créer des bobines neuves identiques très vite.

Onglet Stock de la page Bobines :

- sur chaque ligne : « +1 neuve » (sans confirmation), « Archiver », « Supprimer » ;
- cases à cocher, « Tout choisir », « Choisir les épuisées » ; puis archiver,
  supprimer ou créer N neuves de chaque, 50 au plus à la fois. Seules les bobines
  affichées peuvent rester cochées ;
- « +1 neuve » aussi sur les fiches filament et dans la fenêtre d'une bobine.

Une copie reprend fiche, bobine vide, net neuf et lieu, pleine et en stock.
Archiver sort la bobine du CFS et du stock, et se défait. Supprimer est définitif,
refusé pour une bobine au CFS ; son numéro n'est jamais repris et le journal reste.

Actions du modèle : `finish_spools`, `restore_spools`, `delete_spools`,
`duplicate_spools`. Chacune agit sur toute la liste ou sur rien.

Posée au repos le 8 décembre à 16:55 : `spool-manager-install-v1/pose-gestion-rapide.sh`. Trois fichiers,
redémarrage du seul Moonraker de K1 Control, retour arrière automatique.
