# 116 - Boutons REMBOBINER et DEBLOQUER

Demande de Thomas du 8 décembre 2026. Paquet `packages/k1-control-v1/cfs-buttons-v1/`,
module `kctrl_buttons`, groupe « Bobines » de Mainsail, visibles au repos seulement.

- **REMBOBINER** ramène dans sa case le seul filament engagé. Resté dans le tube :
  à froid, sans mouvement. En tête : références X et Y, 220 °C en PLA (240 °C
  sinon), coupe prouvée, retrait à chaud, rembobinage, chauffes coupées. C'est la
  manoeuvre du 7 décembre 19:20. Le capteur de la case doit voir le filament avant
  la chauffe : la carte refuse sinon.
- **DEBLOQUER** efface l'erreur CFS, arrête ses moteurs, remet à zéro les essais
  automatiques et vide un tube occupé si la tête est vide. Ni chauffe ni axe.

Les deux refusent en impression, en pause et pendant une fin. Aucun ne reprend une
impression. REMBOBINER refuse aussi deux tubes occupés ou une route contradictoire.
Tête au bac : sortie par Y d'abord ; sans références, `G28 X Y` fait Y avant X. Le
Z n'est pas palpé : plateau dégagé.

Retour arrière : `/usr/data/k1-control-v1/backups/cfs-buttons-v1/` (`printer.cfg`,
`kctrl_end.py`), ôter `kctrl_buttons.py` et le cfg, redémarrer Klipper au repos.
