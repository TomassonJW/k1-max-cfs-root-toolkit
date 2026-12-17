# ADR-088 - Garder le Z entre deux impressions

Date : 17 décembre 2026. Statut : posé le 17 décembre à 19:00 ; premier enchaînement pas encore vu.
Complète ADR-045 (buse nettoyée à la main avant tout palpage).

## Contexte

Chaque départ prend sa référence de hauteur en appuyant la buse sur le plateau
(`CX_ROUGH_G28` puis `ACCURATE_G28`). Une buse sale fausse la mesure : Thomas
nettoie donc la buse avant chaque impression. Entre deux impressions enchaînées,
rien n'a bougé en Z : ce nettoyage ne sert qu'à refaire une mesure déjà juste.

## Décision (demande de Thomas du 17 décembre)

- Un interrupteur « Garder Le Z » dans le panneau Divers de Mainsail. Coupé à chaque
  démarrage de Klipper ; jamais enregistré.
- Allumé, une impression qui finit normalement garde sa référence : le `M84` de fin
  est sauté, les moteurs restent sous tension et Klipper garde le Z qu'il a mesuré.
- Le départ suivant refait X et Y (`G28 X Y`) et ne touche pas le plateau. Même
  profil de maillage : le décalage Z de fin d'impression est repris s'il reste à
  0,10 mm du Z du profil ; sinon, et pour un autre profil, le Z enregistré du profil.
- Rien n'est redéclaré : pas de `SET_KINEMATIC_POSITION`, pas de `FORCE_MOVE`.
- Tout ce qui fait perdre ou douter du Z coupe le mode, avec sa raison affichée :
  moteurs coupés (`M84`, `M18`), annulation, arrêt d'urgence, redémarrage, fin
  anormale, palpage Z ou `ACCURATE_G28` hors d'un départ. L'interrupteur éteint veut
  donc toujours dire : la prochaine impression palpe, nettoyer la buse.
- Un départ qui attendait un Z gardé et ne le trouve plus s'arrête avant de chauffer,
  au lieu de palper une buse sale.

## Conséquences

- La première impression après l'activation palpe encore : buse propre.
- Entre deux impressions, les moteurs restent alimentés. Un « Moteurs off » coupe
  le mode.
- Un choc qui ferait sauter des pas au plateau n'est pas détectable ; la garde du bac
  (ADR-087) reste la protection contre ce cas.

Écarté : redéclarer une hauteur après un `M84` (interdit, AGENTS.md), couper seulement
X et Y (le Klipper Creality garderait alors X et Y « référencés » moteurs libres).
