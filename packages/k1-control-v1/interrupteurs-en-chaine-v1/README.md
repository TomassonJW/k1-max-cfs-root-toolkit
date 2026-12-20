# interrupteurs-en-chaine-v1

ADR-092, document 125. **Posé le 20 décembre 2026.** Se pose par-dessus `reprise-preuve-roue-v1`.

| Fichier | Change |
| --- | --- |
| `kctrl_filament_keep.py` | allumer un interrupteur allume ceux d'avant |
| `overlay.js`, `misc-order.js` (dans `spool-choice-gate-v1/www/bobines`) | ordre dans Mainsail |

`deploy.py check`, `install`, `validate`, `rollback`. Après une modification :
`deploy.py manifest`. L'installeur refuse une imprimante occupée et un Z gardé.
