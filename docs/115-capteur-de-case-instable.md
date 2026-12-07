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

`tests/test_cfs_unstable_slot_v9.py` : 206 essais, V5 à V8 rejouées.

## Limites

Pas encore vus : fin, rembobinage répété et relais réels sous la V9. Aucun
relais réel non plus depuis `resilience-v2` (15 novembre). Si la case de
remplacement se lit vide à tort, le relais stock finira en pause.
