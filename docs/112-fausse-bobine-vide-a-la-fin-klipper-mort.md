# 112 - Fausse bobine vide à la fin, Klipper mort (7 décembre 2026)

Pièce `_Card_tray4` terminée à 15:49:56. Preuves locales :
`inventory/raw/20261207-fin-klipper-mort/`.

| Heure | Fait |
| --- | --- |
| 14:50 | CFS 1 : `FILAMENT_ERR[0x50]` sur la case B, voyant rouge. Le filament continue : plus de dix mètres imprimés ensuite, donc fausse alerte |
| 15:49:55 | fin V5 : auto-remplacement coupé, coupe lancée |
| 15:49:58 | interrogation CFS : `key839`, le module stock lance son vidage (`BOX_EXTRUSION_ALL_MATERIALS`, 195 °C) malgré l'auto-remplacement coupé |
| 15:50:16 | coupe faite, fin arrêtée sur `cfs_filament_error`, pas de rembobinage |
| 15:50:18 | le vidage pousse au bac, la garde capteur déclenche l'arrêt d'urgence |
| 15:50:24 | `tmc_uart.py` (constructeur) lève une `TypeError` pendant l'arrêt : Klipper meurt, « imprimante injoignable » |

## Causes

1. Capteur de bobine du CFS 1 menteur (A et B), matériel.
2. Hypothèse V5 fausse : auto-remplacement à 0 n'empêche pas le vidage.
3. Défaut constructeur : un arrêt d'urgence tue Klipper.

## Correctif posé (ADR-082)

Les causes 2 et 3 sont corrigées par `end-false-runout-v6`. Essais : 146 verts.
Après la pose : `ready`, `bus+flush`, une fausse alerte filtrée au démarrage,
aucun vidage lancé.

## Remise en service

- `G28 Y` seul : sortie du bac tout droit, vue à la caméra, pièce (13 mm) non
  touchée, buse à 35 mm. Aucun palpage, aucune chauffe.
- Filament T1B gardé en tête et attribué (`KCTRL_RETAINED_ADOPT`). Le capteur
  de la case B lit vide (masque `c`) alors que le tube lit présent (`2`) : le
  rembobinage serait refusé (`RETRUDE_ERR4`, document 104).

- 16:11 : capteur de B relu présent (`e`). Retrait à chaud à 220 °C, tête
  immobile : recul de la tête puis rembobinage CFS en 16 s. Tube libre (`0`),
  tête vide, attribution levée seule, chauffes à zéro, PLA noir réinscrit sur B.

## Pas encore prouvé

- Une vraie fin d'impression sous V6.
- Un arrêt d'urgence réel avec `tmc_uart.py` corrigé.
- Pendant une impression ou une pause, l'alerte n'est pas filtrée : le voyant
  peut rester rouge.
- Le premier départ après ce retrait manuel (`last_cmd` vaut encore `T1B`).
