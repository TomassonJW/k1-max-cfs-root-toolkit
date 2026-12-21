# ADR-092 - Les trois interrupteurs s'allument et s'éteignent en chaîne

Date : 20 décembre 2026. Statut : accepté, posé le 20 décembre 2026.
Remplace le refus du point 2 d'ADR-090 ; la chaîne elle-même ne change pas.

## Contexte

« Garder le Z », « Garder le filament » et « Sans purge » s'allumaient un par un, dans
l'ordre ; un interrupteur allumé trop tôt était refusé. Thomas veut un seul clic, et les
trois boutons rangés dans cet ordre dans Mainsail, sous « Power ».

## Décision

1. Allumer « Sans purge » allume aussi « Garder le filament » et « Garder le Z ». Allumer
   « Garder le filament » allume aussi « Garder le Z ». L'écran dit ce qui a suivi.
2. Éteindre « Garder le Z » éteint les deux autres, éteindre « Garder le filament » éteint
   « Sans purge » : inchangé. Perdre le Z éteint toujours les trois.
3. Chaque interrupteur passe par la même commande que son propre bouton : aucune garde du
   départ ou de la fin ne change. Un Z déjà gardé n'est pas touché.
4. Mainsail trie ces boutons par nom. La page déjà chargée dans Mainsail
   (`misc-order.js`) change seulement leur place à l'écran : « Power », « Garder Le Z »,
   « Garder Le Filament », « Sans Purge ».

## Écarté

- Renommer les interrupteurs (« 1 Garder le Z »…) : le tri de Mainsail aurait mis « Power »
  en dernier, et les noms connus de Thomas auraient changé.
- Modifier Mainsail lui-même : perdu à la première mise à jour.

## Limite

L'ordre dépend de la façon dont Mainsail 2.18 dessine le panneau. Si elle change, les
boutons reprennent l'ordre alphabétique, sans autre effet.
