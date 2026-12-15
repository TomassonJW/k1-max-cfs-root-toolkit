# 115 - Capteur de case instable : fin, rembobinage, relais (ADR-085)

Date : 7 décembre 2026. Suite des documents 113 et 114.

- [FAIT] Impression lancée sur B vers 17:26. B bascule sans arrêt entre vide et
  présent ; 78 fausses alertes masquées à 17:41, impression intacte. Première
  preuve réelle de la V7.
- [FAIT] La V8.1 affichait un message à chaque faux retour de B.
- [FAIT] B lue vide garde couleur et matière, et sort de `same_material`.
- [FAIT] Relais du 31 octobre, 19:01:00 : groupe de même couleur lu, capteurs de
  case relus, puis `next_tnn`. [HYPOTHÈSE] Cette lecture écarte une case vide.
- [FAIT] `RETRUDE_ERR4` : refus en 25 ms, trame `f7 01 03 16 11 e3`.

`tests/test_cfs_unstable_slot_v9.py` : 225 essais, V5 à V8 rejouées.

- [FAIT] Chargement de B à 17:29:07 : lecture des tubes et des cases, puis `0x10`
  étape 0. B clignote 16 s après la fin de ce chargement.
- [FAIT] 31 octobre : `0x50` en continu de 19:02 pendant et après le chargement de
  A, l'impression est allée au bout.

## Limites

- T1A : capteur mort. La carte refuse de tourner, aucune attente n'y change rien.
  Reste à essayer, au repos : les commandes moteur directes du document 113.

Pas encore vus : fin, rembobinage répété et relais réels sous la V9. Aucun
relais réel non plus depuis `resilience-v2` (15 novembre). Si la case de
remplacement se lit vide à tort, le relais stock finira en pause.

## Pose, 7 décembre 2026

- 18:59 : V9 posée au repos ; 19:08 : attente portée de 120 à 300 s. De 17:30 à
  18:58, B s'était lu vide 142 fois, 3308 s en tout, 170 s au plus long.
- 19:03 : B relu présent juste après le relâchement du tampon du CFS. Une seule
  observation, aucun lien prouvé.
- 19:06 : retrait de T1B à chaud sans passage au cutter. Erreur de méthode de
  l'agent : l'essai de 16:13 suivait une coupe, pas celui-ci. Le CFS a tiré 13 s
  puis refusé (`key849`), filament toujours en tête.
- 19:18-19:20, accord de Thomas : `G28 X Y`, 220 °C, coupe vue par son capteur,
  recul, rembobinage de B réussi. Tête et tubes vides, chauffes à zéro.

## V9.1, 8 décembre 2026 : filament laissé dans le tube

- [FAIT] 10:30:34, B insérée ; la carte avale seule ; capteur perdu à 10:30:47.
  B reste dans le tube et la carte en `RETRUDE_ERR5` (vu au plus tard à 10:31:15).
- [FAIT] Défaut de la V9 : au repos, un rembobinage attendait la case jusqu'à
  quatre fois 300 s et tenait la console. L'attente n'existe plus qu'en impression.
- [FAIT] `BOX_CTRL_CONNECTION_MOTOR_ACTION ACTION=RETRUDE` une seconde puis `STOP`,
  sans capteur de case : B se relit présent, comme le 7 au soir. Le rembobinage
  normal a réussi à 10:48:59.
- [FAIT] 10:53, avalement lancé exprès : même blocage, mais ni erreur ni
  insertion signalées. La V9.1 regarde donc le tube toutes les 15 s au repos.
- [FAIT] 10:57:23, B rembobiné sans commande : `tubes_cleared` à 1.
- Conditions : repos, tête vide, aucune route, un seul tube occupé, carte non
  occupée. Trois essais de huit tractions au plus.
- [INCONNU] Pourquoi une traction réveille le capteur ; un capteur mort (A) ne
  serait pas réveillé.
- [FAIT] 11:01:00, deuxième déblocage sans commande.
- [FAIT] Case lue vide : le module stock passe `vender` à `none` et sort la case du
  relais, matière et couleur gardées. Remettre `unknown` la rend au groupe ; la
  V9.1 le fait au repos dès que la case se relit présente (essai de 11:02:42,
  groupe T1B+T1C relu complet à 11:03:07).

## V9.2, 8 décembre 2026 : rembobinage final refusé

- [FAIT] 16:50:55, fin de Meeples : coupe et recul faits, puis `RETRUDE_ERR7`
  (`key849`) après 40 s. La fin abandonnait sans réessayer, T1C restait dans le
  tube et sa route engagée empêchait la V9.1 de le dégager.
- [FAIT] V9.2 : reprise du rembobinage à la fin et aux changements de couleur ;
  le dégagement du tube accepte la route d'une fin ratée ou celle d'un bouton.
- [FAIT] Posée à 16:56 au repos. 16:56:24 : T1C rembobiné sans commande. Le
  redémarrage avait effacé la route : cela ne prouve pas la reprise à chaud.
- [INCONNU] Cause physique du refus ; la même séquence avait réussi à 09:45.

## V9.3, 8 décembre 2026 : un seul nouvel essai

- [FAIT, vu par Thomas] Le moteur de rembobinage tournait sans entraîner la
  bobine ; fil entassé dans le boîtier, rembobiné à la main, puis le moteur a
  fini. La main a pu jouer dans le rembobinage de 16:56:24.
- [HYPOTHÈSE] Ce patinage explique le `key849` de 16:50:55.
- [FAIT] La V9.2 pouvait relancer le moteur quatre fois à la fin, puis trois au
  repos. La V9.3 s'arrête au deuxième `key849` : fin, changement de couleur,
  repos. Les boutons restent possibles. Le refus immédiat (`ERR4`), sans
  moteur, garde ses quatre essais.
- [FAIT] Posée au repos à 17:13, `kctrl_end.revision` relue. Limite vérifiée par
  les tests seulement.

## V9.4, 15 décembre 2026 : la fin passe outre une case aveugle

- [FAIT] 11 décembre, 09:21 : fin sur T1B, case lue vide 300 s, filament gardé
  en tête. 14 décembre, 22:22 : même attente, capteur revenu après 277 s, puis
  coupe et rembobinage réussis.
- [DÉCISION de Thomas] Une fin coupe et rembobine même si la case ne voit pas
  le filament ; une traction réveille souvent le capteur.
- [FAIT] V9.4 : 60 s d'attente à l'écart de la pièce, puis coupe et recul de
  35 mm (hors des engrenages), puis jusqu'à quatre séries de huit tractions de
  1 s du moteur commun, 60 s d'attente entre deux séries. Capteur revenu :
  rembobinage normal. Jamais revenu : fin en échec, filament coupé, chauffes
  coupées ; le dégagement au repos ou DEBLOQUER prend la suite.
- [HYPOTHÈSE] 35 mm de recul suffisent à sortir le filament des engrenages
  avant la première traction ; la séquence stock compte sur cette distance.
- [À VOIR] Première fin réelle sur case aveugle (`slots_woken`).
