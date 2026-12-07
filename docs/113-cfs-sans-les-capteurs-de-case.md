# 113 - CFS sans les capteurs de case

Suite du document 112. Décision : ADR-083.

## Faits

- Vraie fin de bobine du 15 novembre (document 110) : l'alerte `0x50` et la
  chute du capteur de tube arrivent ensemble. Fausse fin du 7 décembre : 126
  alertes, 696 lectures du tube, jamais tombé.
- Pendant l'alerte, le module stock n'envoie que des lectures, aucun ordre
  moteur : l'ignorer ne change pas l'alimentation.
- Posé au repos, `ready`. `KCTRL_CFS_SENSORS` : CFS 1 cases B, C, D, CFS 2 cases
  A à D, tubes vides. 161 essais verts.

## Reste à essayer, bobine dans A (lue vide), buse nettoyée

1. Chargement : la carte accepte-t-elle une case lue vide ?
2. Rembobinage : `BOX_RETRUDE_PROCESS` avec un autre `TRIGGER`, puis les
   commandes moteur directes (`CTRL_MATERIAL_MOTOR_ACTION`, présente dans le
   module compilé, jamais essayée).
3. Si la carte refuse tout : bloquer mécaniquement le capteur sur « présent ».

## Pas encore prouvé

Une fausse alerte ignorée en impression réelle, et une fin sur case lue vide.
