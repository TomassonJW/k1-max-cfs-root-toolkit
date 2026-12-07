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
