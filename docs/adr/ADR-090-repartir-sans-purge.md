# ADR-090 - Repartir sans purge sur un filament gardé

Date : 19 décembre 2026. Statut : construit et testé hors imprimante, pas posé.
Complète ADR-088 (« Garder le Z ») et ADR-089 (« Garder le filament »).

## Contexte

Quatre enchaînements réussis avec le Z et le filament gardés. Le départ suivant
purge encore 140 mm de filament dans le bac (environ 0,4 g de PLA), puis trace une
ligne d'amorce de 27 mm. Thomas : le filament est le même et la buse n'a pas touché
le plateau, la ligne d'amorce suffit à nettoyer le bout. Il veut un bouton pour
supprimer cette purge, et que chaque mode dépende du précédent.

## Décision

1. Troisième interrupteur Mainsail **Sans purge** (`output_pin sans_purge`, module
   `kctrl_filament_keep`), coupé à chaque démarrage de Klipper.
2. Chaîne stricte : **Garder le Z**, puis **Garder le filament**, puis **Sans
   purge**. Un interrupteur est refusé si le précédent est coupé, avec une phrase
   qui dit lequel allumer. Couper l'un, ou perdre le Z (annulation, moteurs
   coupés, nouveau palpage), coupe les suivants. « Garder le filament » n'est donc
   plus indépendant : ceci remplace le point 1 d'ADR-089.
3. Une fin normale qui garde le filament laisse un ticket : case, position de
   l'extrudeur, longueur reprise par la fin. Il sert à un seul départ.
4. Le départ ne saute la purge que si tout est prouvé : ticket présent, même case
   engagée au CFS, plateau non palpé, filament jamais manipulé depuis, extrudeur
   resté en place à 0,5 mm près. Au moindre doute, la purge habituelle a lieu et
   la console dit pourquoi.
5. Le départ sans purge passe quand même par le bac, plateau baissé de 35 mm : la
   buse y chauffe à la température du fichier et y attend le plateau, pour que ce
   qui coule tombe dans le bac. Le CFS est remis en mode impression avec accusé
   (sans lui, rien ne sort). La seule poussée rend ce que la fin avait repris
   (3 mm mesurés), puis les trois allers-retours habituels et la ligne d'amorce.

## Conséquences

- La purge prouvait que le CFS alimente bien la tête. Sans elle, la preuve est
  l'impression qui vient de finir sur ce même filament. Un CFS qui n'alimenterait
  plus se verrait pendant l'impression, pas avant.
- La ligne d'amorce ne change pas.
- Autre bobine, première impression, départ après annulation ou redémarrage :
  comme avant, avec purge.
- `START_PRINT` et la fin d'impression ne changent pas.
- La pose redémarre Klipper : l'installeur refuse tant qu'un Z est gardé.
