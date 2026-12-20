# reprise-preuve-roue-v1

ADR-091, document 124. **Posé le 20 décembre 2026 vers 10:20.** Se pose par-dessus `sans-purge-v1`.

`kctrl_start.py` remplace celui de `sans-purge-v1` : une purge n'est déclarée bonne que
si la roue de mesure du CFS a compté au moins la moitié du filament poussé. Avant, un
tampon « au milieu » suffisait, même buse bouchée.

`deploy.py check`, `install`, `validate`, `rollback`. Après une modification :
`deploy.py manifest`. L'installeur refuse une imprimante occupée et un Z gardé.
