# 114 - Le CFS avale de nouveau seul (ADR-084)

Date : 7 décembre 2026. Suite du document 113.

## Constat

- [FAIT] À 17:04:54, le CFS 1 signale B insérée (état `0x30`), préchargement
  automatique activé et acquitté à 16:59:58 ; son moteur ne part pas.
- [FAIT] `BOX_SET_PRE_LOADING ADDR=1 NUM=2 ACTION=RUN` fait tourner B 32 s à
  17:05:57. `NUM` est un masque : A=1, B=2, C=4, D=8. `RUN` lance le moteur,
  `OPEN` active le mode automatique.
- [FAIT] Case lue vide : la carte répond OK en 20 ms et ne tourne pas. C'est A.
- [INCONNU] Pourquoi la carte n'avale plus seule. Extinction du CFS non essayée.

## Pose

[FAIT] À 17:08:56, au repos : `ready`, révision `cfs-auto-swallow-v8`, bouclier
`bus+flush`, chauffes à zéro. Retour arrière : README du paquet.
Tests : `tests/test_cfs_auto_swallow_v8.py`, qui rejoue aussi V5 à V7.

## Premiers essais et correction

- [FAIT] B avalée seule à 17:14 (32 s), A à 17:15 (30 s).
- [FAIT] Puis deux refus muets dus à la V8 : A remise dans les 120 s, D sortie
  4,5 s seulement (seuil 6 s). Le CFS n'a pas reçu d'ordre, il n'est pas en cause.
- [FAIT] `cfs-auto-swallow-v8.1` posée au repos à 17:19:49 : ces deux filtres
  retirés, 4 essais par case en 10 min, T1A ignorée (décision de Thomas).

## Reste à voir

Une insertion de D sous la V8.1.
