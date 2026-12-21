# 125 - Interrupteurs en chaîne et rangés dans Mainsail

Demande de Thomas du 20 décembre 2026. Paquet `interrupteurs-en-chaine-v1`, ADR-092.
État : posé le 20 décembre 2026 à 10:32.

## Ce que voit Thomas

Panneau **Divers** de Mainsail, dans cet ordre : Power, Garder Le Z, Garder Le Filament,
Sans Purge.

| Clic | Résultat |
| --- | --- |
| allumer Sans Purge | les trois s'allument |
| allumer Garder Le Filament | Garder Le Z s'allume aussi |
| allumer Garder Le Z | lui seul |
| éteindre Garder Le Z | les trois s'éteignent |
| éteindre Garder Le Filament | Sans Purge s'éteint aussi |
| éteindre Sans Purge | lui seul |

Quand Garder Le Z vient d'être allumé, l'écran rappelle que la prochaine impression palpe
encore, buse propre.

## Preuves

- Tous les tests des départs, reprises et interrupteurs rejoués sur le nouveau module,
  plus la chaîne dans les deux sens, pendant une impression, avec un Z déjà gardé, et sans
  le module « Garder le Z ».
- Ordre calculé sur la liste réelle du panneau, puis essayé dans le vrai Mainsail, dans la
  fenêtre de l'agent seulement.
- Après la pose, sur la machine : chaîne essayée dans les deux sens, ordre vu dans Mainsail
  rechargé. Pas encore vu : une impression lancée après un seul clic.

## Pose

Au repos, redémarre Klipper : un Z gardé serait perdu, l'installeur refuse dans ce cas et
les trois interrupteurs repartent éteints. Dans
`packages/k1-control-v1/interrupteurs-en-chaine-v1` : `deploy.py check`, `install`,
`validate`, `rollback`. Recharger Mainsail ensuite.
