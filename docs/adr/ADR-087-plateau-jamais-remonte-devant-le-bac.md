# ADR-087 - Le plateau ne remonte jamais devant le bac

Date : 16 décembre 2026. Statut : posé le 16 décembre à 17:14, reprise réelle pas encore vue.
Complète ADR-071 (garde du bac) et ADR-081 (reprise).

## Contexte

Le 16 décembre à 12:20, une reprise après « Réessayer » a remonté le plateau de
35 à 2 mm avec la tête en X210 Y291,5, devant le bac. Le plateau a buté et perdu
environ 22,7 mm de hauteur. Récit et mesures : document 119.

La garde ne surveillait que le franchissement de Y300. Plus bas, entre Y280 et
Y300, elle laissait tout passer tant que la tête n'était pas entrée dans le bac.

## Décision

- Garde : un plateau descendu à 34 mm ou plus, tête entre X175 et X220 et au-delà
  de Y280, ne repasse plus sous 30 mm dans cette zone, même par petits pas. Une
  remontée de plus de 3 mm sous 30 mm y est refusée aussi depuis 30 à 34 mm. Le
  seuil de 30 mm d'ADR-071 ne change pas.
- Imprimer ou palper bas dans cette zone reste permis, levés de buse compris :
  le plateau n'y est alors jamais descendu à 34 mm.
- Reprise, quel que soit l'appelant, l'écran compris : la tête sort d'abord à Y273
  à hauteur constante ; un point d'arrêt noté au bac devient Y273 ; la remontée
  stock ne dépasse jamais ce que cette pause a vraiment descendu.
- Refus pendant une impression ou une pause : la buse est coupée, le plateau
  garde sa consigne. Si l'impression finit en erreur, le plateau est coupé dans
  les 5 s. Hors impression, tout est coupé comme avant.

## Conséquences

Un fichier dont la première couche commence exactement dans cette zone, plateau
encore baissé, serait refusé avant tout contact au lieu de rejouer l'accident.
`RESUME STOCK=1` n'échappe pas à ces protections.

Écarté : interdire toute la zone sous 30 mm, ce qui bloquerait les pièces et les
maillages qui vont jusqu'à Y295.
