# 119 - Plateau remonté devant le bac, 16 décembre 2026

Paquet : `packages/k1-control-v1/bin-front-guard-v1`. Décision : ADR-087.
État : posé le 16 décembre à 17:14, machine au repos. Reprise réelle pas encore vue.

## Ce qui s'est passé

Impression multicouleur, filament rouge cassé dans le CFS. Heures du journal.

| Heure | Fait |
| --- | --- |
| 12:11:07 | Chargement de T2A en échec (`key836`), pause. |
| 12:11:08 | Le stock veut remonter le plateau de 35 à 2,2 mm, tête en X210 Y291,5. Refus de notre garde, qui coupe **toutes** les chauffes. Le plateau passera de 55 à 35 °C. |
| 12:15:43 | « Réessayer » à l'écran, purge correcte. |
| 12:18:59 | Le stock appelle `RESUME`. Remontée notée : 11 mm, reste d'un relais de la nuit (`z_safe_pause` 13,168), sans rapport avec cette pause. |
| 12:20:13 | Plateau de 35 à 24 mm, puis retour au point d'arrêt : X210 Y291,5, plateau à 35 mm. |
| 12:20:16 | Le fichier reprend et remonte le plateau à 1,96 mm à cet endroit. La garde laisse passer. Choc. |
| 12:20:37 | Pause. Hauteur perdue : environ 22,7 mm. |

## Sauvetage

Sans redémarrage ni arrêt de l'impression : X et Y refaits, buse nettoyée par
Thomas, hauteur remesurée sur cinq points nus du plateau (écarts de 0,07 mm au
plus avec le maillage) puis contrôlée sur la tour de purge. Reprise à 12:48, couche
rouge refaite, changements suivants corrects. Un décalage X 0,27 / Y 0,10 compensait
le nouveau repère.

## Les trois défauts et leur correction

1. **Zone aveugle.** `kctrl_start_policy.py` : la garde retient qu'un plateau a été
   baissé devant le bac et refuse qu'il y remonte sous 30 mm.
2. **Reprise stock.** `kctrl_start.py` : avant tout `RESUME`, sortie à Y273, point
   d'arrêt ramené à Y273 s'il est au bac, remontée bornée à cette pause.
3. **Plateau refroidi.** `kctrl_purge_guard.py` : pendant une impression ou une
   pause, un refus ne coupe plus que la buse. Une surveillance coupe le plateau si
   l'impression finit en erreur : cette machine n'a pas d'arrêt automatique.

## Preuves

- L'accident est rejoué avec les fichiers en service : plateau à 24,05 mm (24,03
  au journal), puis 1,964 mm devant le bac, sans refus.
- Le même scénario avec ce paquet : le plateau ne remonte pas avant Y273, aucun
  refus, la reprise aboutit.
- Les anciens tests de garde, de départ, de relais et de reprise passent sur les
  nouveaux fichiers. Un seul cas change, volontairement : une pause garée devant
  le bac sort maintenant à Y273 avant la reprise.
- Positions relevées pendant les changements de couleur de l'impression en cours :
  aucun refus par la nouvelle règle.

Pas encore vu : une vraie reprise et un changement de couleur avec ce paquet.

## Fin de l'impression et pose

- 17:07, pièce finie. Fin arrêtée après la coupe : `cutter_position_not_confirmed`.
  Le décalage X 0,27 plaçait la tête à X38,27 ; la fin tolère 0,25 mm autour de X38.
- Décalage remis à zéro. 17:12, garde de fin levée par
  `KCTRL_SENSOR_GUARD_RELEASE` à la demande de Thomas, puis REMBOBINER : T1C
  rembobiné à 17:13, tête vide, chauffes coupées.
- 17:14, pose : `check`, `install`, `validate` réussis. Les deux révisions sont lues
  dans Klipper, décalages à zéro.

Rectificatif : REMBOBINER avait été noté ici comme risquant un arrêt d'urgence dans
les 15 min après une impression. C'est démenti par le journal du 15 décembre : garde
ouverte à 03:27:47, REMBOBINER à 03:34:38, T1B rembobiné à 03:36:17 sans arrêt. Le
16 décembre, l'extrudeur a reculé de 43 mm en tout, dont 35 mm commandés par le
bouton : la coupe recule de 8 mm, elle ne pousse pas. Le bouton n'est pas modifié et
il n'y a pas à attendre. Inconnue : une coupe ratée que le module d'usine recommence.

Reste à corriger : `START_PRINT` remet le décalage Z mais ni X ni Y. Un décalage X/Y
oublié survit donc jusqu'à la fin de l'impression suivante. `kctrl_end.tube` à
`error: cfs_not_ready` après un redémarrage est une lecture faite avant la réponse du
CFS, conservée à l'affichage ; les lectures suivantes ont lieu normalement.

Leçon : un décalage X/Y ajouté en cours d'impression doit rester sous 0,25 mm en X,
ou être remis à zéro avant la fin du fichier.

## Pose

Au repos seulement, après l'accord de Thomas. Depuis le dossier du paquet :
`deploy.py check`, puis `install`, puis `validate`. L'installeur refuse une
impression, une pause, une chauffe ou une tête dans le bac. Il sauvegarde, redémarre
Klipper, vérifie les deux révisions et remet les anciens fichiers au moindre écart.
Retour arrière : `deploy.py rollback`.

`relay-grip-v3` (PR 129, non fusionnée) part aussi de `kctrl_start.py` de
`resilience-v2` : elle devra être refaite sur cette version avant toute pose.
