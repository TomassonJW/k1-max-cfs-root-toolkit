# ADR-089 - Garder le filament en tête, chauffer le plateau pendant le chargement

Date : 17 décembre 2026. Statut : posé le 18 décembre 2026 à 09:01, avant le
premier enchaînement avec « Garder le Z » (ADR-088), à la demande de Thomas.
Complète ADR-074 (l'annulation garde le filament) et ADR-088. Le point 1
(interrupteurs indépendants) est remplacé par ADR-090 dès la pose de `sans-purge-v1`.

## Contexte

Thomas imprime plusieurs pièces à la suite avec la même bobine. Chaque fin
normale coupe et rembobine le filament (décision du 31 octobre), puis le départ
suivant le recharge : du temps et de l'usure pour rien.

Avec « Garder le Z », le départ suivant ne palpe plus. Il ne doit pas pour autant
imprimer sur un plateau froid ou qui vient d'arriver à température : le Z gardé a
été mesuré sur un plateau chaud et stabilisé. Thomas demande que le plateau
chauffe pendant le chargement ou la purge, puis tienne sa consigne au moins
25 s avant la première pièce.

## Décision

1. Second interrupteur Mainsail **Garder le filament**
   (`output_pin garder_le_filament`, module `kctrl_filament_keep`), indépendant de
   « Garder le Z », coupé à chaque démarrage de Klipper.
2. Allumé, une **fin normale** avec filament en tête et route CFS résolue le
   garde : ni coupe ni rembobinage, même finition que la fin sur case lue vide
   (V7) : sortie du bac, `RETAINED_FINISH`, `M84`, chauffes coupées, recharge
   automatique remise. Le `M84` passe toujours par « Garder le Z ».
3. Rien d'autre ne change : annulation (elle gardait déjà), tête vide, route
   introuvable et interrupteur absent finissent comme avant.
4. Le départ suivant n'a pas changé : même case, purge sans recharger (branche
   `keep`) ; autre case, coupe et chargement comme un changement de couleur.
5. Départ sur Z gardé : `M140` seul, puis `KCTRL_BED_SOAK_ARM` compte le moment où
   le plateau atteint sa consigne (à 1 °C près, comme `M190`) pendant X/Y, le
   chargement et la purge. `KCTRL_BED_SOAK` retient ensuite le trait d'amorce, et
   donc la première pièce, jusqu'à 25 s tenues (`bed_soak`). Un plateau qui
   retombe de plus de 3 °C recommence le compte. Annulation, consigne changée,
   impression arrêtée ou 15 min sans consigne : départ arrêté, chauffes coupées.
6. Départ qui palpe : inchangé, `M190` et 20 s avant le contact.

## Conséquences

- La règle « une fin rembobine » ne vaut plus quand Thomas allume cet
  interrupteur : son choix explicite, comme l'annulation.
- La buse refroidit avec le filament dedans ; le départ suivant la réchauffe et
  purge dans le bac, comme après une annulation.
- Après un redémarrage de Klipper, la route CFS est perdue : le départ s'appuie sur
  la tête enregistrée sur disque (ADR-080) pour la même case, et refuse une autre
  case sans route (comportement existant).
- La pose redémarre Klipper : l'installeur refuse tant qu'un Z est gardé.
