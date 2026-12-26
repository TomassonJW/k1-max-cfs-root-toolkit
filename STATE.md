# STATE

## 26 décembre, 16:32 - le décompte apprend des bobines finies, posé

Plus de pesée demandée : la médiane des bobines finies d'un filament corrige le reste des
autres (7 bobines, environ 2 % de trop compté), et une bobine vidée puis relayée pendant une
impression passe seule en « Terminée ». Posé au repos, seul le Moonraker de K1 Control a
redémarré, Klipper prêt. Reste à voir une vraie bobine finir seule. Document 127.

## 26 décembre, 16:16 - prévision des bobines posée, objets exclus compris

Posée au repos à 16:11, sans redémarrage. Première impression suivie : 25 g de trop, à cause
d'un objet exclu en cours de route ; le compteur de bobine, lui, était juste. La prévision
suit maintenant l'avancement dans le fichier, correctif posé à 16:16. Jauge à trois zones pas
encore vue sur une vraie impression. Document 126.

## 26 décembre, 14:45 - prévision des bobines construite, pas encore posée

Demande de Thomas : voir ce que l'impression va encore prendre sur chaque bobine, le
relais éventuel vers la jumelle et le total. Construit et essayé hors imprimante, calcul
vérifié sur les données d'une vraie impression. La K1 imprimait : aucune écriture, la page
en service reste celle du 20 décembre. Document 126.

## 20 décembre, 10:32 - `interrupteurs-en-chaine-v1` posé, machine prête

Demande de Thomas : un seul clic pour les trois interrupteurs, rangés sous « Power ».
Posé au repos, aucun Z gardé : `INSTALLED` puis `VALIDATED`. Chaîne essayée sur la machine
dans les deux sens, ordre vu dans le vrai Mainsail, chauffes à zéro, deux CFS connectés.
Les trois interrupteurs sont laissés allumés, comme avant la pose. ADR-092, document 125.

## 20 décembre, 10:20 - `reprise-preuve-roue-v1` posé, machine prête

Cause du relais raté de la nuit, dite par Thomas : filament coincé à l'entrée de la buse.
Défaut de K1 Control : la reprise a relancé l'impression alors que rien ne sortait, car
elle croyait le tampon du CFS, qui se lit pareil buse bouchée ou non. Elle exige désormais
la roue de mesure du CFS (0,0 mm cette nuit-là, 124 à 149 mm sur 140 quand tout va bien).
Posé au repos, Z gardé perdu avec l'accord de Thomas : `INSTALLED` puis `VALIDATED`, trois
interrupteurs coupés, roue lisible sur les deux CFS, Z 0,110 toujours enregistré à 55 °C,
T1C en tête et enregistré. Pas encore vu : une purge jugée par la roue. ADR-091,
document 124.

## 20 décembre, 05:55 - reste des bobines en direct posé, machine prête

Page Bobines : consommé et reste estimé de chaque bobine pendant l'impression, calculés
dans le navigateur depuis le compteur existant ; décompte de fin inchangé. Posé au repos,
trois fichiers de page, aucun redémarrage : Z et T1C restent gardés. Pas encore vu : le
panneau « Cette impression » pendant une impression. Document 123.

Nuit du 19 au 20 : premier départ sans purge vu (`no_purge` vrai, T1A), impression de
6 h 37 finie, 233,49 g comptés pour 233,15 g prévus. Le relais T1A vers T1C a échoué à
02:17 : chargement refusé à 02:19 par `key845` (buse annoncée bouchée) avec le filament
en tête, reprise par purge au bac à 02:24, impression relancée à 02:25:59 ; une seconde
reprise à 02:28:57 n'est pas expliquée. Z gardé et enregistré à 55 °C : 0,110.

## 19 décembre, 21:46 - `sans-purge-v1` posé, machine prête

Quatre enchaînements réussis avec le Z et le filament gardés, Z 0,035 repris. Demande
de Thomas : supprimer aussi la purge sur un filament gardé, et lier les modes. Troisième
interrupteur « Sans Purge » ; chaîne Garder le Z, Garder le filament, Sans purge. Posé au
repos, Z gardé perdu avec l'accord de Thomas : `INSTALLED` puis `VALIDATED`, trois
interrupteurs publiés et coupés, chauffes à zéro, deux CFS connectés, Z 0,035 toujours
enregistré, T1A en tête et enregistré. Pas encore vu : un départ sans purge. ADR-090,
document 122.

## 18 décembre, 13:55 - premier enchaînement réussi avec les deux interrupteurs

Lu pendant la seconde impression, sans écriture : fin gardée avec T1A en tête, Z gardé
(moteurs restés sous tension, l'écran n'a pas coupé), départ sans palpage, attente du
plateau passée une fois. Première couche de la première impression imparfaite : Thomas
a réglé le Z en direct, 0,045 devient 0,035, déjà enregistré pour le profil à 55 °C ;
celui à 65 °C reste à 0,025. Thomas juge le reste bon. Pas encore vu : la fin de cette
seconde impression et le départ qui reprendra 0,035.

## 18 décembre, 09:01 - `garder-le-filament-v1` posé, machine prête

Posé au repos à la demande de Thomas, pour tester les deux interrupteurs dans le même
enchaînement. `INSTALLED` puis `VALIDATED` : fin `garder-le-filament-v1`, départ
`garder-le-z-v1` conservé, garde du bac `bin-front-guard-v1`, « Garder Le Z » et
« Garder Le Filament » publiés et coupés, plateau à attendre 25 s sur Z gardé, chauffes
à zéro. Pas encore vu : une fin gardée en tête, un départ par la purge seule, l'attente
du plateau. ADR-089, document 121.

## 17 décembre, 19:00 - `garder-le-z-v1` posé, machine prête

Interrupteur « Garder Le Z » (panneau Divers de Mainsail) : une fin normale garde la
référence Z, moteurs sous tension, et le départ suivant ne palpe pas. Posé au repos
après Taluva1, `INSTALLED` puis `VALIDATED` : mode coupé, chauffes à zéro, deux CFS
connectés. Pas encore vu : le rendu Mainsail, une fin gardée, un départ sans palpage.
Second paquet `garder-le-filament-v1` posé le 18 décembre à 09:01 (voir au-dessus).
ADR-088, document 120.

## 17 décembre, 00:58 - `relay-grip-v3` posé, machine prête

Posé au repos après `_cob_goods_PLA_4h0m`, avec l'accord de Thomas. Un redémarrage de
Klipper, installation vérifiée : `kctrl_start` en `relay-grip-v3`, garde du bac
`bin-front-guard-v1` conservée, X et Y remis à zéro dans `START_PRINT`, chauffes à
zéro, deux CFS connectés. Pas encore vu : un vrai filament non accroché, le recul à
chaud, un départ avec cette version. ADR-086, document 118.

## 16 décembre, 17:14 - `bin-front-guard-v1` posé, machine prête

Plateau remonté dans le bac à 12:20, impression sauvée sans redémarrage et finie à
17:07. Fin incomplète : le décalage X 0,27 du sauvetage dépassait la tolérance du
cutter (0,25 mm). T1C rembobiné à 17:13 par REMBOBINER, décalage remis à zéro, puis
correctif posé au repos et vérifié : Klipper prêt, aucun refus, tête et tubes vides.
Pas encore vu : une vraie reprise et un changement de couleur avec ce paquet.
ADR-087, document 119.

## 16 décembre, 01:42 - relais vers C raté, impression reprise

B vide, relais vers C bloqué : biseau qui butait à l'entrée de la buse, recoupé
par Thomas. Un « Reprendre » a purgé et relancé ; température remise de 195 à
200 °C à la main. Correctif `relay-grip-v3` (ADR-086, document 118) refait le soir
sur `bin-front-guard-v1`, avec la remise à zéro X/Y au départ, posé le 17 décembre.

## 15 décembre, 03:37 - V9.4 et boutons posés, T1B rembobiné

Fin de Cardholder x3 vers 03:30 sous V9.3 : case B aveugle, T1B gardé en tête.
03:34, REMBOBINER (version en service) : capteur réveillé, T1B rembobiné, tête
vide. 03:37, V9.4 et bouton REMBOBINER pour case aveugle posés au repos par le
surveillant. Tête et tubes vides, chauffes à zéro. Pas encore vu : une fin ou un
REMBOBINER sur case qui reste aveugle (tractions). Documents 115 et 116.

## 15 décembre, 01:50 - fin sur case aveugle : coupe et rembobinage quand même (V9.4)

Décision de Thomas : une fin ne garde plus jamais le filament en tête parce que
le capteur de case le lit absent. V9.4 : 60 s d'attente, coupe, recul, puis
tractions courtes du moteur commun jusqu'au réveil du capteur, puis rembobinage
normal. Prête et testée ; pose automatique au repos après l'impression en cours.
Document 115.

## 8 décembre, 17:13 - bobine C qui patinait, V9.3 posée

Thomas a vu le CFS tirer le fil de C sans entraîner la bobine : fil entassé dans
le boîtier, rembobiné en partie à la main. Le rembobinage de 16:56:24 n'est donc
pas une preuve d'autonomie. V9.3 posée au repos : après un rembobinage raté
moteur tournant, un seul nouvel essai. Document 115.

## 8 décembre, 16:56 - rembobinage final raté, V9.2 posée

Impression Meeples finie ; rembobinage final de T1C raté à 16:50:55 (`key849`).
V9.2 et boutons corrigés posés : le rembobinage refusé est réessayé. Après le
redémarrage, T1C rembobiné sans commande ; tubes vides. La nouvelle reprise à
chaud n'a pas encore été vue sur la machine. Document 115.

## 8 décembre, après-midi - gestion rapide des bobines, posée à 16:55

Page Bobines : cases à cocher, archivage, suppression et copies neuves, une ou
plusieurs à la fois. Essayée au labo, navigateur et mobile. Posée au repos par
`spool-manager-install-v1/pose-gestion-rapide.sh`.
Document 117.

## 8 décembre, midi - boutons REMBOBINER et DEBLOQUER posés, case A rétablie

`cfs-buttons-v1` et `CONDEMNED` vide en service, boutons dans Mainsail, groupe
Bobines. Essayés tête et tubes vides : réponses justes, aucun effet. Pas encore vu :
REMBOBINER avec un filament en tête. Document 116.

## 8 décembre, 11:24 - fichiers de test Creality plus recopiés

`/etc/init.d/S55klipper_service` les recopiait à chaque démarrage de Klipper.
Il ne le fait plus que si `/usr/data/k1-control-v1/demo-gcodes` existe. Original :
`/usr/data/k1-control-v1/backups/no-demo-gcodes-v1/`. Vérifié au redémarrage
suivant : ils ne reviennent pas.

## 8 décembre, 10:57 - CFS bloqué par un avalement raté, corrigé (V9.1)

Capteur B perdu pendant l'avalement : filament laissé dans le tube, CFS
inutilisable. La V9.1 le rembobine seule au repos, vu deux fois sur la machine ;
elle remet au relais une case déclarée vide qui se relit présente ;
elle ne bloque plus la console hors impression. B débloqué. Document 115.

## 7 décembre, 19:21 - V9 posée, tête vide (ADR-085)

`cfs-unstable-slot-v9` en service, attente du capteur portée à 300 s (absences
relevées jusqu'à 170 s). T1B et T1C de nouveau en relais. Chauffes à zéro.
À 19:06, retrait de T1B lancé sans coupe, contre ADR-037 : refusé (`key849`),
filament resté en tête. À 19:20, retrait normal avec coupe réussi : tête et tubes
vides, tête à X38 Y273. Pas encore vus sous V9 : changement de couleur, relais,
fin. Document 115.

## 7 décembre, 17:08 - avalement automatique du filament, posé (ADR-084)

La carte CFS signale l'insertion sans lancer son moteur ; `cfs-auto-swallow-v8`
le lance à sa place. Vu sur B à 17:14. V8.1 à 17:19 : deux
filtres trop stricts retirés, A condamnée. À voir : D. Document 114.

## 7 décembre, soir - capteurs de case CFS ignorés, posé (ADR-083)

`cfs-slot-sensor-optional-v7` en service : en impression, tube et tête
l'emportent sur la case ; en fin, une case lue vide garde le filament en tête.
Lecture prouvée sur la machine. Pas encore vu en impression. Document 113.

## 7 décembre - fin d'impression et Klipper mort, corrigé et posé (ADR-082)

Fausse « bobine vide » sur T1B en fin d'impression : vidage stock lancé, arrêt
d'urgence, puis Klipper tué par un défaut constructeur. `end-false-runout-v6`
posé au repos : `ready`, bouclier `bus+flush`. Tête sortie du bac (`G28 Y`),
chauffes à zéro. T1B retiré à chaud à 16:13 : tête et tube vides.
Pas encore vu : une vraie fin sous V6. Document 112.

## 15 novembre, 14:36 - relais de bobine raté en impression, repris à la main (document 110)

Vraie fin de T1C à 13:31, pause à 13:39, relais stock vers T1B raté deux fois
(`EXTRUDE_ERR9` puis `key836`), filament de B en tête, extrudeur laissé à
0,28 A, CFS au repos, garde du bac verrouillée au parc. Reprise sans
redémarrage : erreur levée, courant et mode impression remis, 95 mm purgés au
bac avec le tampon lu vidé à chaque poussée, route remise sur T1B
(`BOX_MODIFY_TN_DATA ... PART=filament`), capteur de tête réactivé, un seul
`RESUME_BASE` à 14:36:23. Relu jusqu'à 14:41 : `printing`, aucune erreur.
Pas encore vu : le dépôt au point de reprise (à dire par Thomas) et le retrait
de T1B en fin d'impression. Rien de posé, aucun redémarrage ; sur l'imprimante,
seul `tn_cur_tnn` a été vidé dans `print_file_name.json`, copie gardée à côté.
La mission résilience est en pause sur la question de la pose de la tranche 1.

## 15 novembre, soir - résilience, tranche 2 posée (ADR-081)

Suite du relais raté (document 110). Paquet `resilience-v2` : courant remis
avant le relais, chargement raté repris seul par purge au bac ou pause réelle
avec phrase, « Reprendre » qui sort d'abord du bac (document 111). 388 essais
du relais, les 76 du départ rejoués deux fois, 231 de pose. POSÉ le 15 novembre au repos : `INSTALLED_IDLE_OK` puis `VALIDATED_IDLE_OK`,
tranches 1 et 2 ensemble. En service : départ `resilience-v2`, porte
`resilience-v1`. Pas encore vu sur une impression réelle. Deux échecs de la suite complète ne
viennent pas de ce travail (`test_cfs_direct_owner_offline_v1`,
`test_job_lifecycle_offline_v1`).

## 15 novembre - résilience, tranche 1 construite hors imprimante (ADR-080)

Demande de Thomas : plus d'impasse, plus de commande à taper, plus d'IA pour
dépanner. Onze familles de pannes et onze impasses relevées dans le code
(document 109), sept principes fixés (ADR-080), six tranches.
Paquet `resilience-v1`, tranche 1 : filament en tête noté sur disque, fin
ratée qui ne bloque plus le lancement suivant, sortie du bac après un départ
arrêté, page Bobines qui l'explique, installeur à quatre fichiers qui défait
sa propre pose. 152 tests du départ, 171 de la porte, 70 de la page, 231 de
pose, 49 pannes provoquées dans l'installeur (48 vues, une équivalente).
Rien posé, relevé pas fait : une impression tournait (lancée vers 12:01, fin
attendue vers 15:17), aucun accès à l'imprimante de toute la mission. En
service, inchangé : `start-load-recovery-v1`.

## 15 novembre, 11:53 - départ repris posé et validé au repos (ADR-079)

Même panne à 11:28 sur T1C (`key837` après deux « buffer is always full »,
filament en tête) : du 12 au 15, quatre chargements depuis une tête vide sur
sept l'ont dit au moins une fois, deux départs arrêtés.
`start-load-recovery-v1` en service : `kctrl_start.py` à `dbdb1554...`,
révision relue, phase `idle`, délai de reprise 180 s, Klipper redémarré une
fois. Avant la pose : pause stock levée (`CLEAR_PAUSE`) et tête sortie du bac
vers Y273, accord de Thomas. Après : T1C réattribué au filament en tête
(`KCTRL_RETAINED_ADOPT`), accord de Thomas. Pas encore vu sur une impression.
Document 108, sections 8 à 10.

## 12 novembre - départ repris après un chargement stock raté, construit hors imprimante (ADR-079)

Départ de 17:04 arrêté : le chargement stock de T1B a amené le filament en
tête, puis `key837` (« buffer is always full ») et pause stock ; la garde du
bac a refusé la remontée du plateau et coupé les chauffes. Relancé à 17:43, le
départ a purgé T1B lui-même et l'impression est partie. Paquet
`start-load-recovery-v1` : la même reprise dans le même départ, preuves
lues avant tout effet, une seule fois, sinon arrêt chauffes coupées.
90 tests du module, 102 de pose. Rien posé, relevé pas fait. Document 108.

## 12 novembre, 16:27 - garde capteur CFS V2 posée et validée au repos (ADR-078)

`cfs-sensor-guard-v2` en service : `PREFLIGHT_OK` (24 épingles),
`INSTALLED_IDLE_OK`, `VALIDATED_IDLE_OK`, Klipper redémarré une fois, ni
chauffe, ni mouvement, ni filament. `auto_refill` à 1, garde à l'écoute du CFS
(`tap_seen` 10, `tap_dropped` 0). Pas encore vue sur une impression.
Document 107, section 10.

## 12 novembre - garde capteur CFS V2 construite hors imprimante (ADR-078)

Cause de la pause de la nuit : la V1 a coupé l'auto-remplacement à 04:25:06 ;
la fausse erreur de 06:04:09 a donc mis en pause et purgé, alors que la même
erreur à 04:22:06, auto-remplacement actif, n'avait rien fait. La V2 ne coupe
plus : elle tient l'auto-remplacement à 1 en impression et parle en pause.
164 tests du module (vraies lignes de la nuit rejouées), 98 tests de pose.
Relevé en lecture seule à 10:29 : 24 épingles identiques, V1 en place.
Rien posé. Détail : document 107.

## 12 novembre - fausse fin T1B en impression, reprise sauvée, impression finie

`key839` du CFS 1 sur la case B à 06:04:09 alors que la bobine était pleine ;
routine stock de 3000 mm au bac puis CFS laissé au repos (`mode = 0`), sans mou.
Reprise : `tn_cur_tnn` vidé (sauvegarde sur la K1), `BOX_SET_BOX_MODE ADDR=1
MODE=PRINT NUM=B`, purge 50 mm, retour au point exact, un `RESUME_BASE`.
Fichier `complete` à 09:53, fin V5 `complete`, cibles zéro. `filament_useup`
reste à 1. Rien posé ni redémarré. Détail : document 106.

## 5 novembre - exigence `box.t_command` vide retirée des préflights

`spool-manager-install-v1` (pose et `update`), `end-no-stock-flush-v5`,
`cold-push-guard-v1`, `resume-reload-guard-v1`, `flash-log-level-v1` : valeur
connue et stable au lieu du vide. Rien de posé sur la K1, `validate` bobines en
lecture seule `VALIDATED_OK`. `kctrl_spools.py` corrigé pour la même lecture à
l'exécution et posé au repos par `deploy.py update` : `VALIDATED_OK`, révision 36,
7 bobines. Klipper non redémarré. Détail : document 105, section 11.

## 5 novembre, 01:23 - garde capteur CFS posée et validée au repos

`cfs-sensor-guard-v1` en service dans Klipper : `INSTALLED_IDLE_OK`,
`VALIDATED_IDLE_OK`, relecture indépendante bonne, Klipper redémarré une fois,
ni chauffe, ni mouvement, ni filament. Pas encore vue sur une impression.
`box.t_command` : mémoire du dernier `Tn`, pas une commande en cours, vidée par
le redémarrage. Une poussée à
la main dans les 15 min après une fin arrête la machine :
`KCTRL_SENSOR_GUARD_RELEASE` d'abord. Détail : document 105, sections 11 et 12.

## 4 novembre - geste 5 validé, première fin réelle sous V5 bonne

Petite impression en quatre couleurs de 23:32 à 00:25, 18,6 g décomptés,
bobines pesées avant et après par Thomas : « ça correspond », à la précision
d'une balance peu fine sur très peu de matière. Pas de pesée saisie dans la
fenêtre : `counting_verified` reste faux. Fin V5 à 00:25, non surveillée en
direct et relue après coup : rembobinage de `T1D` accusé, `phase=complete`,
`auto_refill` rendu, tête libre, cibles zéro. Le premier essai de 23:21 s'est
arrêté sur le filament rouge cassé, réparé à la main par Thomas ;
`kctrl_purge_guard` a refusé la remontée du plateau dans le bac pendant
l'erreur. `box.t_command` reste à `T1` au repos, à prévoir pour le prochain
préflight. Détail dans `HANDOFF.md`.

## 3 novembre, 01:46 - module bobines qualifié avec Thomas, gestes 1 à 4

Lot L dans le vrai Mainsail : type de bobine vide, bobine créée et pesée,
écriture au CFS au repos, retrait et remise d'une bobine. Défaut du geste 4 :
une bobine retirée garde au CFS sa matière et sa couleur avec `vender`
`none`, et restait affichée. Corrigé (`vender` `none` vaut vide), posé au
repos le 3 novembre à 01:40 par `deploy.py update` : premier essai refusé par
la comparaison des bobines et rendu exact (`UPDATE_FAILED_ROLLED_BACK`), second
`UPDATED_IDLE_OK` puis `VALIDATED_OK`. Un fichier remplacé, seul le Moonraker
K1 Control redémarré, ni Klipper ni G-code. Revu en direct : retrait vu, remise
« inconnue » avec sa candidate, « C'est elle » la raccroche à `T1B`. 7 bobines,
révision 25, Moonraker à 26 Mo. Geste 5 fait le 4 novembre (section au-dessus).
PR #95 fusionnée.
[Document 102](docs/102-gestion-des-bobines-plan-v1.md).

## 2 novembre, 08:43 - module bobines posé et validé au repos (ADR-075)

Après la fin V5, dans l'ordre du verrou K1 et sur la demande de Thomas
(« Faire dans l'ordre prévu? ») : relevé à 08:39:50 identique à celui du
1er novembre et au manifeste, `PREFLIGHT_OK` (16 fichiers épinglés,
49 matières), puis `deploy.py install` de 08:40:33 à 08:40:51 : repos
revérifié, sauvegarde sur la K1, seul le Moonraker K1 Control redémarré,
`INSTALLED_IDLE_OK` ; `validate` : `VALIDATED_OK`. Bibliothèque neuve
(révision 0, aucune bobine), huit emplacements CFS lus dont six à voir,
Moonraker à 27 Mo, swap +20 ko. Ni Klipper, ni G-code, ni écriture CFS, aucun
mouvement. Dans le vrai Mainsail, le bouton « Bobines » est dans la barre du
haut et ouvre la fenêtre par-dessus l'écran ; sur téléphone, bouton rond en
bas à droite. Les préflights et retours arrière de `end-overlap-v2`,
`end-rewind-confirm-v3`, `end-separated-v1`, `retained-start-v1` et
`end-after-refill-install-disabled-v1`, qui figent les anciennes pages,
refusent désormais. Reste la qualification avec Thomas (lot L).
[Document 102](docs/102-gestion-des-bobines-plan-v1.md).

## 2 novembre, 08:37 - fin V5 posée et validée au repos (ADR-076)

Sur le GO de Thomas (« Ok, go pour la pose, je suis pas loin »), dans l'ordre
du verrou K1 (fin V5, puis module bobines) : préflight `PREFLIGHT_OK` à 08:31
(23 fichiers épinglés), puis `deploy.py install` de 08:35:47 à 08:36:19 :
repos revérifié, sauvegarde sur la K1, Klipper redémarré,
`INSTALLED_IDLE_OK`, aucun traceback ; `validate` : `VALIDATED_IDLE_OK`.
`kctrl_end` tourne en révision `end-no-stock-flush-v5`, phase `idle`,
`auto_refill` 1, rien de sauvegardé ni à remettre. Relecture à 08:36:26 :
`standby`, cibles zéro, `t_command` vide, garde à froid en service. Aucune
chauffe, aucun mouvement, aucun filament. L'échange de cases pour `T1A` n'est
pas fait. Suite : surveiller la première fin réelle sous V5 ; la garde capteur
CFS se pose après sa validation.
[Document 104](docs/104-poussee-a-froid-du-31-octobre-garde-et-fin-v5.md).

## 1er novembre, 16:15 - garde capteur CFS contredit : construite et testée hors imprimante, pas posée (ADR-077)

Paquet `cfs-sensor-guard-v1` : module Klipper `kctrl_sensor_guard`, désactivé
par défaut, qui tourne sur la K1 sans le PC. Pendant l'impression, un slot qui
signale un défaut de filament sans preuve d'une vraie fin (masque
`connections` ou ligne de queue) pendant 180 s et 400 mm, tête chargée, marque
l'impression : auto-remplacement coupé, relu deux fois à 0, rétabli au
`START_PRINT` suivant. Après la fin du fichier, pendant 15 min, une poussée
nette de plus de 1 mm hors des étapes de coupe, de rembobinage et de
finalisation de la fin K1 Control arrête la machine avant la mise en file.
Rejouée hors imprimante sur les fins du 15 septembre, du 31 octobre et du
1er novembre : la première poussée stock de 80 mm après la fin arrête la
machine, 0 mm sorti ; la vraie fin de T1B du 31 octobre et la suite du
13 septembre ne sont jamais marquées. 126 tests ciblés verts, 18 mutants sur
18 tués. Compromis : une vraie fin de bobine pendant une impression marquée
donnerait probablement une pause au lieu d'un relais. Aucune lecture ni
écriture sur la K1. Pose après celle de la fin V5 et la validation de sa
première fin.
[Document 105](docs/105-garde-capteur-cfs-contredit-et-fin-sure.md).

## 1er novembre, 10:51 - macros de Mainsail rangées en trois panneaux

Thomas a éteint la K1 avant 10:13 et l'a rallumée vers 10:41 (99 s de
fonctionnement à 10:42:48), confirmé par lui. Klipper `ready` à 10:42:11.
Sur le GO de Thomas (« Oui, range-les »),
`mainsail_macro_groups.py` a relu `standby` puis écrit à 10:44:22 la seule clé
`macros` de l'espace `mainsail` de la base Moonraker : mode expert, panneaux
Bobines, Plateau et Réglages, 11 boutons. Relue identique, aucune autre clé
changée, aucun redémarrage, aucun G-code, aucun fichier sur la K1. Une
première ouverture de Mainsail a pris des 502 de la passerelle ; à 10:46:33
tout répondait et la page rechargée s'est connectée, cause non établie.
Captures sur écran large et sur téléphone conformes. À 10:50 : `standby`,
aucune clé changée depuis la pose. Sauvegarde hors Git, retour arrière par
`--rollback` sans redémarrage.
[README du paquet](packages/k1-control-v1/mainsail-ui/README.md).

## 1er novembre, 09:42 - T1A retirée à chaud, buse nettoyée, K1 au repos

Thomas a rallumé la K1 à 08:36. Un premier rembobinage de `T1A` à froid, à
08:47, a été refusé par le CFS (`key849`) : la tête tenait encore le filament,
une erreur de méthode. Le retrait a ensuite suivi la procédure normale, Thomas
présent : homing XY à 09:07, buse à 220 °C, coupe au cutter prouvée par son
capteur à 09:18, rétraction de la tête, puis rembobinage réussi à 09:27, après
un refus immédiat à 09:19 où le capteur de bobine de la case A lisait vide.
Nettoyage de la buse à 150 °C par Thomas, chauffes coupées à 09:35:38. À
09:41:39 : `standby`, cibles zéro, XY référencés, Z non référencé, capteur de
tête libre, `t_command` vide, `filament_useup` et `auto_refill` à 1. Restent
l'échange de cases pour `T1A`, puis la pose de la fin V5.
[Document 104](docs/104-poussee-a-froid-du-31-octobre-garde-et-fin-v5.md),
section « Matin du 1er novembre ».

## 1er novembre, 07:40 - fin de nuit : même chaîne qu'au 31 octobre, arrêtée au début de la poussée

L'impression de nuit s'est terminée normalement à 07:13:52. À la première
interrogation CFS qui a suivi, 1,5 s plus tard, `key839` sur `T1A`
(`filament_useup` et `auto_refill` à 1) a relancé la routine Creality
« extrude all material » ; la fin V4 a coupé le filament à 07:13:57 puis
échoué sans rembobiner. La routine a mené la tête au bac, plateau déjà bas
(Z 56,95, garde du bac), et lancé une poussée de 80 mm à 195 °C. La
surveillance locale l'a arrêtée par un arrêt d'urgence à 07:14:08 : moins de
0,2 mm poussés. Klipper a quitté seul à 07:14:14 (exception TMC Creality) ;
rien redémarré. À 07:39, K1 pas rallumée : filament coupé dans la tête, pas
rembobiné, tête au-dessus du bac. La fin V5 aurait coupé l'auto-remplacement
environ une seconde avant `key839` : probable, pas prouvé. La cause à la source
reste la fausse erreur de `T1A`.
[Document 104](docs/104-poussee-a-froid-du-31-octobre-garde-et-fin-v5.md),
section « Nuit du 1er novembre ».

## 1er novembre, 03:40 - poussée à froid du 31 octobre : garde en service, fin V5 prête (ADR-076)

Le 31 octobre à 19:07, à la fin d'une impression, le CFS signalait `T1A` en
erreur filament depuis le relais `T1B -> T1A` de 19:01, bobine pleine. Pendant
la coupe de la fin V4, `key839` a lancé la routine Creality « extrude all
material » ; la fin V4 s'est arrêtée en échec et a coupé la chauffe, mais la
routine a poussé douze fois pendant que la buse refroidissait de 159 à 36 °C,
jusqu'à l'arrêt d'urgence de Thomas à 19:16. PTFE sorti de son raccord ; tête
vidée et `T1A` rembobinée le soir même, rien de cassé. Creality a commenté le
refus d'extrusion à froid de Klipper. Garde à froid `cold-push-guard-v1` posée
au repos le 31 octobre à 23:46 : `PREFLIGHT_OK` (23 fichiers épinglés
identiques), `INSTALLED_IDLE_OK`, `VALIDATED_IDLE_OK`, puis `PROBE_REFUSED_OK`
(poussée de 0,5 mm refusée buse à 24 °C, E inchangé) ; relue active après le
redémarrage de la K1 par Thomas. Fin V5 `end-no-stock-flush-v5` : coupe
l'auto-remplacement CFS avant la coupe et le remet ensuite ; 173 tests et sept
mutants détectés, pas posée. Impression de nuit partie à 00:45 sous la garde et
la fin V4.
[Document 104](docs/104-poussee-a-froid-du-31-octobre-garde-et-fin-v5.md).

## 31 octobre - écritures sur la flash : cause trouvée, usure lue, parade 1 posée

Les 46 Mo par minute écrits sur la flash pendant une impression viennent du
montage `sync` de `/usr/data`, posé par le script d'usine de Creality sur une
partition sans journal ext4 : chaque ligne de journal (90 à 110 par seconde,
0,8 Mo de texte par minute, surtout `master-server` et `display-server` réglés
en débogage, puis `klippy.log`) force la réécriture d'une page de 4 Kio, du
bloc qui décrit le fichier et un vidage du cache de la puce, 59 fois le texte.
Au repos, la K1 écrit encore environ 24 Mo par minute (1,4 Go par heure),
surtout le dialogue CFS de Creality dans `klippy.log`. Les fichiers d'état
Creality pèsent moins d'une écriture par seconde ; K1 Control n'écrit rien.
Usure : la puce eMMC de 7,8 Go (probablement une iNAND 7250) déclare 70 à 80 %
de vie consommée pour sa mémoire de type A, 0 à 10 % pour le type B, réserve
normale ; historique inconnu, registre à relire chaque mois. Rester allumée
sans imprimer multiplie par 3,5 l'usure d'une journée de 4 h d'impression. Parade
recommandée : éteindre la K1 quand elle ne sert pas, puis `log_level` de 1 à 3
dans `log_config.json` (environ 10 Mo par minute attendus en impression) ; ce
second geste est posé depuis le 31 octobre à 23:48 (paquet
`flash-log-level-v1`, sauvegarde sur la K1, rien redémarré) ; après le
rallumage du 1er novembre, la flash reçoit 12,0 Mo/min en impression sur
10 minutes (contre 46,6) et 19,3 au repos sur 3 minutes (contre 23,6), les
journaux Creality étant presque muets (6 ko/min). Filtrer le dialogue CFS de
`klippy.log` ou retirer le `sync` demanderait chacun une mission et une ADR.
Seul changement sur la K1 : ce fichier Creality. L'arrêt d'urgence de 19:16 vu
pendant la mesure vient de Thomas, après un bug de fin d'impression traité
dans une autre session.
[Document 103](docs/103-ecritures-flash-cause-usure-parade.md).

## 31 octobre - gestion des bobines : lots A à K construits, rien d'installé

Plan V1 écrit pour gérer les bobines dans Mainsail (document 102) : composant
Moonraker `kctrl_spools`, stockage JSON sur la K1, matière et couleur
synchronisées dans les deux sens par `KCTRL_FILAMENT` au repos avec relecture,
décompte par segment depuis la position E (purges comprises), fenêtre Bobines
dans Mainsail. ADR-075 acceptée par Thomas : les données vivent dans K1
Control, sur la K1. Au 1er novembre, lots A à K construits et testés hors
imprimante (PR brouillon #95, CI verte), dont le labo, le rendu sur le vrai
Mainsail relayé en lecture seule et le paquet de pose
`spool-manager-install-v1`, dont le relevé et le préflight sont verts sur la K1
au repos à 19:34, sans rien écrire. Restent la pose, après la fin V5 et un
nouveau relevé, et la qualification. Sur la K1, lectures seules, aucun fichier
ni réglage changé ; pendant une impression, marge large en mémoire et
processeur ; la K1 écrit d'elle-même environ 40 Mo par minute sur sa
flash (8,5 Go en 3 h 43 depuis son démarrage), rien de K1 Control. Le « reste
100 % » de la fenêtre de départ pour une bobine sans puce n'est pas une mesure ;
le lot H, construit, le remplacera à la pose.
[Document 102](docs/102-gestion-des-bobines-plan-v1.md).

## 2 octobre, 12:53 — une annulation garde le filament et libère le départ (ADR-074)

Une annulation laissait la fin en `failed` (buse descendue à 140 °C par la
commande stock avant la coupe) et bloquait tout nouveau départ ; le
redémarrage qui la libérait perdait la route CFS. `kctrl_end.py` V4 ne coupe
ni ne rembobine plus à l'annulation : tête chargée, il sort du bac si besoin,
fait la fin stock sans ses commandes `BOX_*`, coupe les chauffes et se libère
en gardant l'emplacement. Posé au repos : `INSTALLED_IDLE_OK`, puis
`VALIDATED_IDLE_OK`, 19 fichiers épinglés identiques. Tests 85 + 35. Pas
encore observé sur une vraie annulation. [Document 101](docs/101-annulation-garde-le-filament-pose.md).

Le surveillant de reprise de nuit (ADR-073) n'existe plus : `/tmp` a été
effacé par un redémarrage de la K1.

## 24 septembre, 01:01 — reprise automatique bornée en service (ADR-073)

Surveillant externe à Klipper lancé au repos dans `/tmp` de la K1 : en pause
stable d'au moins 60 s, G-code libre, axes `xyz`, après 300 s d'impression,
il envoie `RESUME`, au plus 15 fois espacées de 150 s. Aucun module, restart,
départ ou fin touché. Tests 6/6, lecture réelle et survie à la session SSH
vérifiées. Non prouvé sur un vrai `key837`. [Document 100](docs/100-reprise-automatique-de-nuit.md).

## 24 septembre — reprise après changement raté : blocage corrigé et posé

Le 23 septembre au soir, après un changement de filament raté (`key837`) en
cours d'impression, RESUME a rechargé et purgé correctement puis l'impression
est restée figée : le rechargement `T1A` vidait le capteur de tête avec
l'alarme de fin de bobine armée ; la pause qui en résultait et le fichier
s'attendaient l'un l'autre. ADR-072 et [document 99](docs/99-reprise-apres-changement-rate-pose.md).

`kctrl_tool_change.py` coupe désormais cette alarme pendant les seize
rechargements `T1A`..`T4D` et la rallume après `M400`, sans rien ajouter
d'autre. Posé au repos le 24 septembre à 00:48 (horloge K1) par
`resume-reload-guard-v1` : `INSTALLED_IDLE_OK`, 16 rechargements actifs,
0 traceback, puis `VALIDATED_IDLE_OK` indépendant. Les 19 fichiers du départ,
de la fin, du CFS et des configurations sont relus identiques ; départ et fin
au repos, CFS 1 et 2 connectés. Sauvegarde :
`/usr/data/k1-control-v1/backups/resume-reload-guard-v1`.

Non prouvé physiquement : aucune vraie reprise après changement raté depuis la
pose. Les `key837` eux-mêmes restent possibles ; ils redeviennent récupérables
par RESUME. Un redémarrage de Klipper en pleine impression a perdu une pièce le
même soir : jamais de pose ni de redémarrage pendant une impression.

## 23 septembre — reprise et fin validées en réel ; température corrigée à froid

Le paquet `retained-start-v1` est posé : cinq modules ajoutés, configuration de
départ remplacée, sauvegarde exacte et redémarrage du service Klipper. La pose
puis une validation indépendante sont vertes ; même mesh et mêmes offsets,
filament resté engagé, références effacées, fin V3 inchangée. Capture privée :
`20260923-retained-start-install-v1`. Aucun mouvement ni chauffe pendant la pose.

Thomas autorise maintenant le homing avec filament engagé après son nettoyage
manuel à 150 °C et retour à la température de contact prévue. Aucun brossage
fixe ; décrochage en Y et vitesses normales. Plateau >=30 mm jusqu'à la sortie
du bac. Après autorisation explicite d'écrire/tester l'intégration locale, le
coordinateur, les deux déployeurs et leurs régressions obtiennent 376 tests ciblés
verts. Thomas confirme le cycle réel « impeccable » : homing frais, T1B conservé,
purge et boule décrochée, amorce, deux couches et retrait normal. Fin V3
`complete`, sans `rewind_not_confirmed`, chauffes coupées. Ne pas rejouer le test.

Son observation révèle aussi le T0 redondant qui prend le relevage après amorce
pour une couche ultérieure et remonte prématurément de 195 à 200 °C. Le delta
`preserve-active-tool-target-v1`, limité à `kctrl_start.py`, est posé et validé
indépendamment à froid. Une sélection déjà prouvée conserve la consigne courante
sans alignement de fiche ni appel CFS. Un vrai changement conserve sa route.
Ce dernier delta n'a pas fait l'objet d'une autre impression physique.

État final : prêt/standby, chauffes zéro, tête détectée vide après retrait,
aucune route CFS, deux unités connectées, fin au repos, même mesh 11 × 11,
courant E nominal et références effacées. Avant le prochain print : retirer le
carré et nettoyer la buse pour le nouveau homing. La prise depuis une tête vide
n'a pas été requalifiée par cet essai conservant le filament ; la cause unique
du key837 initial n'est pas isolée.
Voir [document 98](docs/98-reprise-filament-engage-et-regles-corrigees.md).

## 23 septembre — nouveau départ interrompu : key837 au chargement T1B

Le blocage de fin est bien levé, mais le démarrage suivant échoue à la prise.
Deux signaux de prise et des avances E sont commandés ; le CFS signale toujours
sa réserve pleine, coupe/recharge en interne, puis émet `key837`. Le message
K1 Control « CFS qui abandonne » vient ensuite. Les capteurs détectent bien le
filament ; `enabled=false` désarme seulement leur alarme. Le correctif de fin
n'a pas été exécuté et les 22 empreintes attendues sont conformes.

Diagnostic passif uniquement. Machine prête, fichier en erreur, chauffes zéro,
tête chargée, aucune route CFS validée. Aucun arrêt d'urgence, redémarrage ou
nouvel essai. La roue n'a pas été observée par Thomas : cause exacte de la
prise inefficace encore inconnue, aucun réglage moteur modifié sur supposition.
Lire [le document 97](docs/97-demarrage-t1b-key837-du-23-septembre.md) avant toute
récupération. Réutiliser le collecteur existant pour un futur essai borné avec
observation de la roue et du débit, sans rejouer le démarrage complet à l'aveugle.

## 23 septembre — fausse fin incomplète corrigée et blocage levé

Après une impression complète de Thomas, retrait T1B confirmé physiquement et
acquitté `OK` par le CFS, V2 échouait sur `rewind_not_confirmed` : elle attendait
que la mémoire de route se vide spontanément. V3 ajoute uniquement la mise à
jour logicielle constructeur après ACK et tête vide stable. Les séquences de
chargement, coupe et moteurs restent identiques.

`end-rewind-confirm-v3` est installé et validé à froid : un fichier remplacé,
22 empreintes vérifiées, backup exact, même mesh 11 × 11 et mêmes offsets.
La garde de départ lit désormais `idle`, sans défaut ni opération en cours ;
tête vide, aucune route, deux CFS connectés, cibles zéro, axes non référencés.
Aucune chauffe, aucun mouvement/filament, aucune impression et aucun M112.
184 tests ciblés verts ; suite entière : 1883 verts, 2 xfail et les deux échecs
délibérés déjà documentés par la CI. Pas de nouvelle fin physique exécutée.
La prochaine impression normale vérifiera cette dernière confirmation.
Lire [le document 96](docs/96-fin-rewind-not-confirmed-correction.md).

## 22 septembre — V3 : purge et retrait confirmés ; arrêt envoyé par Codex

Thomas confirme la purge puis le rembobinage. La tête se libère environ 0,9 s
après le lancement CFS ; l'extrudeur reste programmé pour 7,5 s, comme la
primitive constructeur. Codex envoie M112 après une image masquée par une main,
puis le surveillant renvoie un arrêt à tort après shutdown. La fin complète
et le parc restent non qualifiés. Accès récupéré sans effet physique :
ready/standby, cibles zéro, tête libre, deux CFS connectés sans route, axes
non référencés. Pas de nouvelle palpation sans nettoyage frais. Pilote V3 clos,
interdit de rejeu ; politique locale d'arrêt unique/pause froide testée.
Lire [le document 95](docs/95-essai-v3-retrait-observe-arret-codex.md).

## 22 septembre — essai V2 clos KO au chargement ; machine récupérée

Dernier état : Thomas confirme finalement redémarrage, retrait terminé et
nettoyage buse/plateau. Une lecture et la caméra confirment tête libre, aucune
route, cibles zéro, XY seuls référencés. Le filament est récupéré manuellement ;
le démarrage intermittent et le retrait automatique restent non qualifiés.

Actualisation : récupération logicielle seulement. Thomas signale le retrait
officiel encore indisponible et un nouveau redémarrage nécessaire. La capture
passive suivante voit coupe puis retrait depuis l'interface, buse en chauffe
vers 200 °C, tête encore chargée ; fin non confirmée. Aucun nouvel essai lancé.

Le surveillant a envoyé l'arrêt d'urgence après huit messages full alors que
le capteur de tête était actif depuis 33,449 s et E encore commandé à 3 mm/s.
Pas d'erreur console avant cet arrêt ; débit physique non confirmé. Ni pause
prévue ni retrait V2 exécutés. L'ancien surveillant était trop large : ne pas
rejouer cet essai ou désactiver simplement sa protection.

Service Klipper puis verrou MCU récupérés sans commande physique. État final
ready/standby, chauffes zéro, tête chargée, aucune route déclarée après reset,
axes non référencés ; 22 empreintes inchangées. Aucun retrait ni nouvel essai.
La buse n'est plus réputée propre pour une palpation après cette insertion.
Le diagnostic du chargement et la récupération filament restent nécessaires.
Le successeur local startup-grip-observer-v2 distingue les phases : 89 tests
verts et rejeu de trois captures. Il conserve les deux chargements réussis
et arrête encore le cas actuel, dont la route n'était pas confirmée. Thomas
pense qu'aucun filament n'est sorti sans en être certain ; nouvel essai demandé,
mais retrait officiel surveillé et nettoyage restent à confirmer d'abord.
Lire [le document 94](docs/94-essai-v2-arret-surveillant-chargement.md).


## 21 septembre — retrait coordonné V2 installé ; essai physique restant

Récupération manuelle terminée après extinction/rallumage : la coupe officielle
a été sautée sur capteur de tête vide, puis le CFS a répondu OK au retrait.
L'effort moteur rapporté ne prouve ni dommage ni absence de dommage. V1 était
revenu idle au reboot ; les anciennes mentions « retrait en attente » et
« V1 verrouillé en échec » ci-dessous décrivent l'état historique du KO.

Sur le GO suivant, V2 est posé à froid : un fichier remplacé, backup V1 exact,
nouveau processus Klipper confirmé, 22 empreintes et validation indépendante
vertes. 199 tests ciblés passent. Version end-overlap-v2 active/idle,
physical_validation=false. Aucun mouvement commandé ni chauffe ; caméra
avant/après examinée. Aucun mesh actif et offsets zéro conservés tels que
trouvés après le reboot manuel ; axes désormais non référencés.

Buse sale, plateau propre mais haut : aucun palpage ni nouveau cycle à ce
stade. Le prochain geste est un nettoyage frais de la buse avant préparation
des références puis du cycle intégré supervisé. Ne pas rejouer le test V1.
Lire [le document 93](docs/93-retrait-cfs-chevauchement-v2-pose.md).


## 21 septembre — essai retrait séparé KO ; chevauchement corrigé hors imprimante

Coupe/relâchement OK, tête restée au cutter, retrait T1B refusé key849/0x19 ;
CFS rouge, aucun rembobinage visible, tête encore détectée chargée. Chauffes
zéro, Klipper prêt, phase failed, sans M112 ni nouvel essai. V1 reste installé
et verrouillé en échec. Le M400 ajouté après les deux rétractions supprimait
le chevauchement des 15 mm lents avec le CFS : différence réelle confirmée.
V2 corrige cet ordre localement, 170 tests ciblés verts avec une vraie file
simulée et un témoin négatif V1. Non installé, pas encore de paquet de pose.
Retrait officiel de récupération demandé ; résultat humain encore attendu.
Lire [le document 92](docs/92-retrait-cfs-chevauchement-moteurs-v2.md).


## 21 septembre — retrait CFS séparé installé et actif, validation physique restante

La mission « prépare puis installe directement, GO » est close côté pose :
`separated-end-v1` remplace deux fichiers, est actif et au repos. 22 empreintes
et deux backups exacts confirmés indépendamment ; tête vide, aucune route,
chauffes zéro, axes libérés. Aucun mouvement ni essai physique pendant la pose.
Profil `default` et offsets XYZ zéro réellement observés conservés sans mouvement.
Lire [le document 91](docs/91-retrait-cfs-separe-installe-a-froid.md) et le paquet
`packages/k1-control-v1/end-separated-v1/` pour la reprise et le rollback.
Les essais V1/R2 sont clos KO ; ne pas les rejouer. Le nouveau retrait supprime
le trajet au bac, vérifie les ACK et attend l'état CFS. Sa qualification
physique reste à faire ; le chargement intermittent n'est pas déclaré corrigé.
142 tests ciblés verts ; suite complète 1668 verts, les deux échecs historiques,
2 xfail et 55 sous-tests verts. Ne pas relever le plateau depuis une position
incertaine. Aucun nouveau GO technique nécessaire pour achever la pose autorisée.


Last updated: 2026-09-21


21 septembre, pose réalisée. **Fin CFS installée désactivée et validée à froid**
(document 87, capture `20260921-cfs-end-disabled-install`). La récupération
manuelle du matin était bien terminée : aucune pause/route, tête vide, chauffes
zéro. Les 24 chemins correspondent ; sept fichiers posés, transition réelle
Klipper et deux validations froides, puis contrôle HTTP indépendant et navigateur
réel Bobines/Mainsail. Aucun mouvement ni chauffe. Géométrie initiale inactive/Z
zéro préservée, garde de pose corrigée pour ne pas imposer l’état historique.
`kctrl_end.enabled=false`, aucun travail de fin pendant, porte normale disponible.
Reste la qualification active du cycle ; l’état matériel n’est pas bloqué.

21 septembre, étape suivante. **Affichage de fin CFS et paquet de pose désactivée
préparés hors imprimante** (document 86). Bobines/Mainsail donnent priorité à la
fin pendante ou échouée ; la porte bloque un nouveau départ avant ouverture SD
ou mapping. 203 tests Python ciblés et 33 tests Node verts. Sept fichiers figés,
24 chemins de préflight, backups/rollback et validation froide documentés ;
générateur local sans transport, aucun déploiement exécuté. Prochaine action :
préflight frais puis pose désactivée et validation à froid. Défaut installé
inchangé ; aucune connexion K1 pendant cette préparation.

21 septembre, qualification suivante. **Firmware de fin CFS vérifié en lecture
seule ; candidat corrigé selon la chronologie réelle, 72/72 tests** (document 85).
Le prédicat compilé retourne `do_resume_status` ; sa sortie à la fin du fichier
justifie l'attente différée. Le cutter ne se relâche qu'après retrait dans la
récupération observée : sa coupe est désormais exigée avant rembobinage, son
relâchement avant finalisation. 16 empreintes identiques avant/après ; aucune
écriture distante, commande G-code ou action physique. Cibles zéro, axes libérés,
tête détectée vide, aucune route T1/T2. Suite : 1 538 réussis, 2 échecs antérieurs,
2 échecs attendus et 55 sous-tests réussis. Prochaine préparation : affichage de
fin et paquet de pose/rollback ; aucun nouvel audit identique nécessaire.
Candidat désactivé et non installé ; défaut de fin installé toujours présent.

21 septembre, suite autorisée. **Correctif ADR-069 construit et testé hors
imprimante ; 66/66 tests ciblés, désactivé, aucune pose** (document 84).
`kctrl_end.py` choisit la route CFS fraîche après relève, diffère la fin jusqu'à
la sortie du lecteur, exige la preuve de coupe puis un retrait unique. Les
chauffes sont coupées et contrôlées en cas d'erreur, avec un minuteur séparé
du verrou G-code. Aucun nouvel effet sur la machine, aucune connexion K1.
Suite complète : 1 532 réussis, deux échecs antérieurs reproduits sur `6fd0f7e`,
deux échecs attendus et 55 sous-tests verts. Défaut installé toujours présent.
Prochaine étape : qualification à froid en lecture seule du firmware exact
(`if_in_resume`, événements cutter, intégration). Affichage de la fin différée
à compléter avant activation ; pas de simple passage à `enabled: true`.
Les entrées ci-dessous décrivent l'historique.

21 septembre. **Incident de fin après relève T1A → T1B expliqué en lecture seule
(document 83) ; ADR-069 proposée, aucun correctif posé.** Le dernier fichier
`10h37m` passe sur T1B le 18 à 16:29, atteint sa fin à 19:50, mais notre macro
vise encore T1A. Le stock refuse aussi la coupe (`if_in_resume=True`) ; notre
séquence poursuit le retrait puis `BOX_END` malgré la tête chargée. `key839`,
travail finalement annulé le 21 à 09:22 après coupe/retrait manuels confirmés.
Trois défauts de sélection reproduits hors machine ; 21 assertions historiques
et 7 tests de lecture bornée verts, qui ne qualifient pas une correction.
Six empreintes inchangées avant/après ; au dernier contrôle, chauffes zéro,
axes libérés, tête détectée vide, aucune pause. Priorité : route fraîche,
coupe confirmée et sortie sûre de reprise avant une nouvelle fin autonome.


15 septembre, 19:00. **Audit de l'impression multicolore de 18:02 (document
82) : fin propre en 42 s, ADR-067 validée sur une fin réelle ; zéro pause,
zéro silence du bus sous la garde (ADR-068, preuve décisive encore à venir)
; trois relances de chargement sur cinq, 5 sur 6 depuis le CFS 1 sur deux
impressions.**
- Fin : notre retrait de `T2B` en 28 s (coupe, rembobinage, « tete vide »),
  puis `BOX_END` devant une tête vide en 14 s, 0 tronçon, aucune alerte.
- Bus : 1 218 questions au CFS 2, 0 muette ; trois réponses finies par `F7`,
  une question retenue 314 ms et répondue ; le rapport du capteur en veille
  toutes les 5 s (le cas du matin) ne s'est pas produit.
- Changements : 200 s sans relance (purge 280 mm, 2 min 14 s, 67 %), 285 à
  290 s avec ; un chargement raté coûte 85 à 90 s. Relances `T1A`, `T2D`,
  `T1D` ; hypothèse : le chemin du CFS 1 vers le hub, pas la bobine noire
  seule. Geste pour trancher : échanger noir et bleu entre les deux CFS.
- Total 26 min 01 s contre 23 min 25 s la veille, tout l'écart dans les deux
  relances de changement.

15 septembre, 18:00. **Garde du bus posée et vérifiée au repos (ADR-068) ;
macros de fin essayées à blanc ; tout est en place, la prochaine impression
tranche (pauses `key831`, fin d'impression).**
- `/usr/share/klipper/klippy/extras/serial_485.py` remplacé par notre
  enveloppe (sauvegarde `.bak-20260915`), pose finale à 17:52, Klipper prêt
  à 17:52:55. Après toute réponse finie par `F7`, la question suivante attend
  300 ms. Compteurs dans l'objet `serial_485 serial485` (`kctrl_calls`,
  `kctrl_seen`, `kctrl_marked`, `kctrl_held`, `kctrl_unknown`) : `calls` et
  `seen` montent au repos, donc les questions du module compilé passent par
  la garde et leurs réponses sont lues ; `marked` et `held` restent à 0 tant
  qu'il n'y a pas d'impression. Preuve décisive : `silences_cfs.py` sur la
  sortie de `bus.sh` après la prochaine impression, zéro question muette
  après `F7`.
- `_KCTRL_UNLOAD` et `_KCTRL_UNLOAD_CHECK` se rendent sur le Klipper réel
  (essai à blanc à 17:49, tête vide, messages attendus, rien ne bouge).
- Retour arrière : recopier le `.bak-20260915` et redémarrer Klipper.
- 8 tests pour la garde, 1 466 verts au total ; README du paquet
  `cfs-bus-guard-v1` ; documents 80 et 81 mis à jour.

15 septembre, 14:20. **La fin d'impression vide la tête par nos soins avant
la fin stock (ADR-067, posé à 14:03, Klipper prêt à 14:04) ; lectures du
journal bornées et testées ; l'audit en direct alerte sur la boucle de fin ;
garde du bus écrite, pas posée (document 81).**
- `END_PRINT` et `CANCEL_PRINT` appellent `_KCTRL_UNLOAD` avant
  `END_PRINT_NO_M84` : buse à sa température (200 °C au moins), coupe,
  `BOX_RETRUDE_MATERIAL_WITH_TNN TNN=<emplacement>` (dernier changement
  d'outil de notre enveloppe, sinon le filament du départ, retenu dans
  `START_PRINT.active_tool`), puis relecture du capteur de tête par
  `_KCTRL_UNLOAD_CHECK`. Aucune erreur levée. Première fin réelle à observer
  avec `audit-live.sh` ; ce que fait `BOX_END` devant une tête vide est
  l'inconnue.
- Première pose à 14:00 en erreur : Klipper coupe les ` ;` en ligne, un
  message en avait un ; corrigé, test ajouté, seconde pose à 14:03.
- Journal : `dd` borné (32 Mo au repos, 3 Mo en impression, `nice`, lignes
  coupées) dans les deux `.ps1` d'audit, `purges.sh` et `bus.sh` ;
  `tests/test_lectures_journal_bornees_v1.py` interdit tout autre accès.
- Audit : alertes « extrude all material », tronçons, `box_end` > 150 s,
  Pause pendant la fin, journal muet, mémoire < 40 Mo, `filament_useup` ;
  rejeu du 15 (alertes) et du 14 (aucune).
- `T1A` rembobiné par Thomas à 13:23 (`BOX_RETRUDE_MATERIAL_WITH_TNN
  TNN=T1A`, 20 s) ; la tête à la purge ensuite est la séquence stock.
- Garde du bus (document 80, remède 3) :
  `packages/k1-control-v1/cfs-bus-guard-v1/serial_485.py`, 6 tests ; pose sur
  décision de Thomas.

15 septembre, 13:15. **Fin d'impression en boucle puis plantage de Klipper ;
le plantage vient de notre lecture du journal.**
- 12:03, fin de `…Shell_PLA_8h16m` : au lieu de couper et rembobiner, le
  module CFS prend la branche « extrude all material, last_cmd: T1A ». Il
  pousse environ 2,0 m de `T1A`, par tronçons de 80 mm, jusqu'à 12:20. La Pause
  demandée par Thomas n'est pas appliquée.
- Vers 12:20, notre `tail -n 600000 klippy.log` fait tomber la mémoire
  disponible à 9,8 Mo. Klipper se fige et s'arrête (buse lue à 0 °C, MCU buse).
  Redémarré à la demande de Thomas, prêt à 12:36:09.
- Retrait de `T1A` : coupe réussie à 12:50, mais rembobinage jamais lancé.
  Nouvel essai à 13:02 en échec (`key841`, `macro_cut_err`), tête garée en
  X38 Y100.
- Trois scripts du dépôt lisent encore le journal sans borne : à corriger avant
  tout usage en impression.
- Document 81, alertes et correctifs : à faire (HANDOFF).

15 septembre, 10:45. **Pauses `key831` de la nuit expliquées (document 80) :
le CFS 2 n'entend pas une question d'état partie moins de 100 ms après la
réponse du capteur du CFS 1 quand elle vaut 1, dont l'octet final `F7` est
l'octet qui ouvre toute trame. Hors de notre code ; rien modifié sur la
machine.** Impression `4x1x3SHELL_4x2x4 LU - Topped Rail - MultiBin
Shell_PLA_8h16m` (lancée le 14 à 23:42:27, sur `T1A`) mise en pause par le
module Creality à 05:15:21, 08:01:10 et 09:24:23, relancée par Thomas ; 88,7 %
à 10:43. Déclencheur : tension du filament `T1A` signalée par le CFS 1 à
03:45:58 ; depuis, le module interroge ce capteur toutes les 5 s et il répond
toujours 1. Le 15 : 139 questions sur 139 perdues à moins de 100 ms de cette
réponse, 20 sur 861 entre 100 et 300 ms, aucune au-delà ; 8 554 sur 8 554
répondues à moins de 100 ms d'une autre réponse du CFS 1 ; aucun contrôle faux
sur 38 966 trames. Après la reprise de 09:39, 37 silences de 10:14 à 10:48,
deux fois quatre de suite : une pause peut revenir avant la fin. Le 13, même
tension, réponses du capteur finies par `FE` puis `CF` : 13 questions sur 13
répondues dans la même situation. Remède proposé, à instruire puis à décider
par Thomas : retenir toute question 300 ms après une réponse finie par `F7`.
Contrôle avant et après : `scripts/audit-en-direct/silences_cfs.py`.

14 septembre, 23:30. **Impression multicouleur suivie en direct de 22:30:56 à
22:54:21 (`MultiColo_Cube_PLA_15m31s`, cinq filaments) : aucune pause, aucun
code d'erreur du CFS ; ADR-065 validé sur cinq changements ; départ ADR-066
passé sans arrêt. Audit écrit (document 79, sections 9 et 10).** Chaque
changement dure 201-202 s, dont 134 s de purge : le module Creality pousse par
tronçons d'au moins 140 mm (`box_need_clean_length: 140` dans `box.cfg`) à
140 mm/min, donc 280 mm pour 181 à 266 mm demandés par le trancheur (1120 mm
poussés pour 883 demandés). Départ de 5 min 55 s, dont 80 s perdues par une
relance Creality sur le noir T1A, buse à 200 °C (le noir a raté 2 chargements
sur 2 le 14, les autres 1 sur 6). Source de la vitesse de 140 mm/min inconnue
(journal « max_volumetric_speed: 14 », fiche 00001 à 10, fichier à 23-24,
module compilé). Outils d'audit versionnés dans `scripts/audit-en-direct/`.
Rien n'a été modifié sur la machine. Correctifs classés : volumes de purge du
trancheur à 336 mm³ au plus quand la couleur le supporte (Thomas), vitesse de
purge à instruire, trois gestes pour trancher la relance du noir.

14 septembre, 22:31. **ADR-066 installé à 22:16 ; audit en direct armé à
22:30 ; impression multicouleur lancée par Thomas à 22:30:56, en cours de
suivi (départ sur `T1A`, plateau 55 °C, buse 195 °C).** Copie du
cfg depuis `main` (`e8cf8f8`) machine à l'arrêt, empreinte conforme,
sauvegarde `k1-control-owned-start-print-v2.cfg.bak-20260914-adr066`, Klipper
redémarré et prêt à 22:16:43, aucune erreur de configuration ni Traceback au
démarrage, `_KCTRL_ASSERT_CFS_OK` et `_KCTRL_START_STOPPED` chargés, contrôle
essayé à vide (aucune pause) : aucune réponse, chauffes et état inchangés. Le
comportement sur une vraie pause reste à observer.

14 septembre, 22:10. **Correctif ADR-066 écrit et testé hors machine
(installé à 22:16, voir au-dessus).** `START_PRINT` lit la pause à trois endroits (après le
changement d'outil, après les tentatives, avant la ligne d'amorce). Si le CFS
a abandonné, ou si quelqu'un a mis en pause pendant le départ : buse et plateau
coupés, pause effacée, impression en erreur, à relancer depuis le début. Deux
tentatives de chargement au lieu de quatre. 12 tests nouveaux, suite complète
verte (1251). Inconnu : un nouveau départ juste après un tel arrêt n'a pas été
rejoué sur la machine.

14 septembre, 21:40. **Départ et changements de couleur expliqués depuis les
journaux (document 79), à la demande de Thomas ; audit en direct à faire
pendant une impression qu'il lancera.** Le départ normal (12 septembre, 23:20,
deux minutes) est la séquence Creality : chauffe à 200 °C, poussée du CFS seul
jusqu'à la tête, morsure de l'extrudeur confirmée par le tampon, purge de
140 mm à l'aveugle, essuyage, puis notre ligne d'amorce. Aucune relance sur 14
chargements au départ du 10 au 12 septembre ; une seule coupe sur tête chargée en 19 départs
depuis le 10 (00:53, ratée). Au changement vers le noir (14 septembre, 20:34),
le rembobinage complet puis la réinsertion sont la relance Creality
« l'extrudeur n'a pas mordu » : tampon « plein » à 12 lectures (20:34:55 →
20:35:41), nouvelle coupe, rembobinage, réinsertion, prise en 7 s ; même
relance sur le blanc (20:47:06), aucune sur le bleu. Cause de la première
morsure ratée inconnue (pointe écrasée par la lame ou faux « plein »). Deux
défauts de notre code confirmés et non corrigés : le départ de 18:30 a tracé la
ligne d'amorce à 18:39:33 alors que le CFS était en erreur depuis 18:36:22 ;
quatre tentatives de chargement enchaînées sur un filament cassé (7 minutes).
Thomas a donné son accord pour les deux correctifs, en cours (ADR-066). Rien
n'a été touché sur la machine.

14 septembre, 21:05. **Correctif ADR-065 installé à 21:00 : l'alarme de fin
de bobine est coupée pendant chaque changement de couleur, puis rallumée.**
Le `3DBenchy_C2` a fini à 20:56:58 ; son dernier changement (T1, blanc) est
passé sans pause à 20:50:21. Installation après 3 minutes de machine au
repos : fichiers de la machine identiques à `main` d'avant, sauvegardes
`.bak-20260914-adr065`, copie conforme (empreintes), service relancé à
21:00:33, « wrapped T0,…,T15 » à 21:00:50, prêt à 21:01:06, `KCTRL_TOOLS`
répond. Après le redémarrage, alarme coupée et tête vide ; `START_PRINT` la
réarme. Reste à l'observer sur une impression multicouleur : « runout alarm
off during Tn », aucune pause.

14 septembre, 20:50. **Première impression multicouleur (`3DBenchy_C2`,
quatre filaments) : le premier changement de couleur mettait l'impression en
pause. Corrigé dans `kctrl_tool_change` (ADR-065), écrit et testé, à
installer entre deux impressions.** Journal : T3 (bleu, T2B) part à 19:19:16
et retire le rouge devant le capteur de tête, que `START_PRINT` arme pour la
relève. « runout event detected » à 19:19:35 ; la pause attend la fin du
changement et tombe à 19:22:36, 12 ms après « T3 fait ».
`BOX_CHECK_MATERIAL_REFILL` coupe ensuite le capteur (19:22:42, « no auto
refill »). Thomas a repris à 20:22:44. T0 (noir) est passé de 20:34:05 à
20:37:30 sans pause, alarme toujours coupée : le changement stock tourne bien
alarme coupée. Correctif : alarme coupée juste avant la commande stock si
elle était armée, rallumée après `M400`, même sur erreur. Le capteur reste
lu, la pause sur tête vide est inchangée. Tests : 31 dans le fichier
(7 nouveaux, dont 5 rouges sur l'ancien module) ; suite 1411 verts,
2 rouges préexistants. Plus tôt dans la soirée, rouge T2A laborieux :
`key836` à répétition au chargement (18:18 → 18:38), `key845` à 18:36:22,
`key847` (« empty printing ») à 19:00:52 en impression, filament cassé deux
fois au buffer. Thomas l'a débloqué à la main (filament poussé de 1 mm,
autre entrée du buffer). Hypothèse d'un filament cassant, non vérifiée.
Rien n'a été touché sur la machine.

14 septembre, 18:20. **La copie de maillage est à 65 °C, plus à 70.**
Thomas : « ça n'a aucun sens de laisser 5 °C sans maillage ». Machine en
`standby`, sauvegardes `.bak-20260914-1810` de `printer.cfg` et
`k1-control-saved-vars.cfg`. `KCTRL_MESH_COPY SOURCE=…t055… BED_TEMP=65` a
créé `k1_p001_t065_r001_n11x11` (bloc identique au 55, Z 0,065) ; le bloc
autosave du 70 et `z_k1_p001_t070_r001_n11x11` retirés par script (refus si
55 et 65 différaient), Klipper relancé. Après redémarrage : `KCTRL_Z_LIST` =
default, 55 et 65 ; 49 °C refusé, 50 et 60 → 55, 61, 65 et 70 → 65, 71
refusé ; le 65 se charge ; profil actif remis sur le 55. Aucun code changé.

14 septembre, 18:15. **Deux demandes de Thomas, installées machine à l'arrêt
(`standby`, porte vide) : un maillage sert à ±5 °C de sa température, avec
une copie du 55 pour 70 °C ; et l'envoi de G-code depuis le gestionnaire de
fichiers de Mainsail, réparé.** Sauvegardes `.bak-20260914-1755` de
`printer.cfg`, `k1-control-owned-start-print-v2.cfg`,
`k1-control-saved-vars.cfg`, `kctrl_mesh.py`, `nginx-active.conf` et
`S57k1_control_gateway`. *Maillage* (ADR-064) : `START_PRINT` et
`KCTRL_PROFILE_NAME` prennent le profil le plus proche à 5 °C près, le plus
froid à égalité ; `KCTRL_MESH_COPY` (`kctrl_mesh.py`) crée une bande depuis
un maillage existant. Posés (md5 `50e6e350…` et `8e2c55ad…`), Klipper
relancé à 17:58:06 ; `KCTRL_MESH_COPY BED_TEMP=70` a créé
`k1_p001_t070_r001_n11x11`, bloc autosave identique au 55, Z 0,065 recopié ;
après redémarrage le 70 est chargé ; 50 et 60 °C → 55, 65 et 75 °C → 70,
62 °C refusé avec la sortie indiquée ; profil actif remis sur le 55. Pas de
copies 50/60/65 (la tolérance les couvre). *Envoi de fichiers* : 4 essais de
Thomas refusés à 17:49–17:50, journal nginx « Permission denied » sur
`tmp/nginx-client-body` : `/usr/data/k1-control-v1/tmp` était en 700 root,
les workers www-data n'écrivaient aucun corps de plus de 16 Ko ; plafond
100 Mo trop bas pour ses fichiers. `S57k1_control_gateway` remet `tmp` en
711 à chaque démarrage, `/server/files/upload` passe en flux direct vers
Moonraker jusqu'à 1024 Mo (délais 900 s). Posé à 17:59 avec le geste
Bobines du HANDOFF précédent (script dans `state/`, « balise deja en place »),
`nginx -t` ok, `/` et `/bobines/` 200 avec balise. Preuve depuis le PC par
4409 : 78 Ko → 201 en 1,8 s, 156 Mo → 201 en 59 s ; fichiers de test
supprimés. Tests : suite 1403 verts, 2 rouges préexistants
(`test_cfs_direct_owner_offline_v1`, `test_job_lifecycle_offline_v1`) ;
`test_stock_derived_cycle_activation_v1` instable, rouge aussi sur `main`.
Reste : Z du 70 à affiner sur le carré, envoi réel par Mainsail à observer
par Thomas.

12 septembre, 23:30. **Premier départ réel par la fenêtre à 23:17 : Thomas
a lancé BIN4U depuis Mainsail, raccordé T1A → T1B dans la fenêtre, « c'est
ce que j'attendais ».** Journal : « bobines raccordees pour BIN4U… », « lance
avec T1A=T1B », ligne de départ « filament 1 du fichier (T1A) -> emplacement
T1B (raccorde sur la page Bobines) », cibles 55 / 190 ; impression en cours
(13 h 38 annoncées), rien touché sur la machine depuis. Point 2 du flux
quotidien : fait. Sur sa question « impossible de rendre ça persistant si on
met à jour Mainsail ? » : Mainsail est livré dans le dossier de version de
K1 Control (`releases/K1-CONTROL-V1.0.0`, `current` y pointe), aucun
`update_manager` Moonraker ne le touche, et le nginx de la machine n'a ni
`sub_filter` ni `addition` (pas d'ajout à la volée). Réponse retenue :
`S57k1_control_gateway` relance `mainsail_overlay_patch.py` (à poser dans
`state/`, hors du dossier de version) à chaque démarrage de la passerelle, et
la procédure de version recopie `www/bobines/`. Écrit et testé (21 tests
page/fenêtre), **pas encore posé : la machine imprime**. À faire à l'arrêt :
`cp` du service dans `/etc/init.d/` (755), déplacer le script de `current/`
vers `state/`, puis `S57k1_control_gateway restart` et vérifier « balise
deja en place » au démarrage. PR #58 fusionnée à la clôture de cette
session. Doc 78, ADR-063.

12 septembre, 22:58. **La fenêtre Bobines dans Mainsail, installée à
22:52 (PR #58, toujours ouverte), sur le refus de Thomas de la page :
« je veux démarrer de Mainsail, un popup s'affiche contenant l'interface,
et une fois les filaments bien sélectionnés, l'impression part » ; et la
lenteur du message d'attente corrigée.** Machine à l'arrêt (`standby`,
vérifié avant chaque geste). La même interface (`bobines.js`, montée par
`overlay.js` dans un shadow DOM) couvre Mainsail d'elle-même dès qu'un
départ est retenu, « Lancer l'impression » fait partir le fichier et la
fenêtre se retire ; « Réduire », Échap ou un clic à côté laissent une
pastille en bas à droite ; la page `/bobines/` reste pour un téléphone,
Fluidd ou l'écran. Lenteur : le balayage des `T` passait l'expression sur
chaque bloc d'un mégaoctet (8,2 s sur BIN4U, 50,9 Mo) ; un test préalable
par bloc (`may_hold_tool`) le ramène à 0,85 s. Déploiement 22:50–22:53 :
sauvegardes `.bak-20260912-2250` de `nginx-active.conf` et de
`kctrl_print_gate.py` ; module, six fichiers `www/bobines/` (644/755) et
`mainsail_overlay_patch.py` (dans `current/`) copiés, md5 identiques au
dépôt ; les deux anciens blocs nginx remplacés par les trois nouveaux
(`/bobines`, `/bobines/`, `= /index.html` sans cache, en-têtes repris),
`nginx -t` ok, passerelle rechargée ; balise ajoutée à l'index de Mainsail
(copie `index.html.bak-20260912-225208`) ; Klipper relancé à 22:52:44
(l'attente BIN4U de Thomas, retenue depuis 22:24, est tombée avec lui : à
relancer), journal « wrapped SDCARD_PRINT_FILE », aucune erreur. Mesures
sur la machine à 22:55, `printer/print/start` → `pending 1` : BIN4U 2,4 s
(8 s et plus avant), cube 0,25 s ; abandons propres. Dans le vrai Mainsail
(navigateur) : départ du cube → fenêtre en 0,4 s ; « Réduire » → pastille ;
pastille → fenêtre avec le message Klipper derrière ; abandon en deux temps
→ « Impression abandonnée, rien n'a chauffé », fenêtre retirée, `pending
0`, `standby`. Tests : 58 (module) + 20 (page et fenêtre, dont 17 node) ;
suite 1371 verts, 2 rouges préexistants. Reste : premier départ réel par la
fenêtre, à observer par Thomas ; fusion de #58. Doc 78, ADR-063.

12 septembre, 22:10. **Point 2 refait sur la consigne de Thomas (« je veux
être obligé de choisir avant le départ ») : la porte de départ et la page
Bobines, installées à 22:02 (PR #58, ouverte).** Avant cela, à 21:24–21:26,
fusion dans `main` de #53, #57 (remplace #55, fermée), #56 et #54 ; la
machine portait déjà #53/#57 depuis 21:00, `kctrl_mesh.py` de `main` (#54 +
#56) posé ce soir. Déploiement machine à l'arrêt (`standby`, carte inactive,
vérifiés avant chaque geste) : sauvegardes `.bak-20260912-2210` du `.cfg`,
de `nginx-active.conf` et de `kctrl_mesh.py` ; `kctrl_print_gate.py`
(nouveau), `kctrl_mesh.py`, le `.cfg` et `www/bobines/` copiés, sommes md5
identiques au dépôt ; bloc `location /bobines/` et redirection `/bobines` →
`/bobines/` insérés avant `location /`, passerelle rechargée (un premier
403 : `cat >` crée en 600, droits 755/644 posés) ; Klipper relancé à
22:02:05, prêt en 7 s, journal « kctrl_print_gate: wrapped
SDCARD_PRINT_FILE », aucune erreur. Preuve de la retenue à 22:05 :
`printer/print/start` du cube → `pending 1`, état `standby`, cibles 0 / 0,
fenêtre Mainsail émise (`action:prompt_begin Choix des bobines`), filament
1 PLA 000000 « PLA Geeetech » utilisé, identique à T1B ; filament 2 déclaré,
non utilisé ; `KCTRL_GATE_CANCEL` → `pending 0`, fenêtre fermée, rien n'a
chauffé. Page `/bobines/` (passerelle, port 4409) servie (200, `no-cache`),
vue au repos avec les six bobines réelles. L'appariement automatique
(ADR-062) reste en repli. Reste : premier départ réel par la page, à
observer par Thomas ; fusion de #58. Doc 78, ADR-063.

12 septembre, 21:05. **Points 4 et 2 du flux quotidien installés sur la
machine (PR #53 + #55), sur le « je voudrais installer les modules » de
Thomas, après son recalibrage complet.** Machine à l'arrêt (`standby`), Z
sauvé 0,065 par Thomas. Déploiement 20:59–21:00 : sauvegardes
`.bak-20260912-2100` de `kctrl_slot_map.py` et
`k1-control-owned-start-print-v2.cfg`, copies de ces deux fichiers et de
`kctrl_tool_change.py` (nouveau) aux versions de
`feat/appariement-automatique-des-bobines`, Klipper relancé par
`S55klipper_service restart`, prêt en 10 s, aucune erreur. Vérifié :
journal « kctrl_tool_change: wrapped T0…T15 », `KCTRL_TOOLS` répond,
`KCTRL_MATCH CHECK=1 FILE=_Cube_PLA_24m21s.gcode` répond « 2 filaments
déclarés, 1 utilisé ; filament 1 PLA 000000 -> T1B ; filament 2 PLA 8080FF
sans bobine de cette couleur, la plus proche T2D, déclaré mais non utilisé ;
contrôle seul, rien écrit ». Reste à observer : le premier démarrage réel
depuis Mainsail (lignes « appariement sur le fichier » puis `cmd_T vtnn=`
dans le journal). Aucune PR fusionnée ; #53, #54, #55, #56 ouvertes.

11 septembre, 21:00. **Boulon de plateau perdu dans la nuit, trois relevés
refaits, outil « quatre vis seulement » écrit, testé et installé (PR #56).**
Les relevés de 02:38, 03:08 et 03:33 sont propres en eux-mêmes mais le
plateau bouge entre les quadrants (0,25 à 0,56 mm, contre 0,03 la veille) et
son bord avant creuse de 0,5 mm au milieu (plat la veille) : tôle pliée par
ses fixations, pas voilée. Le profil `k1_p001_t055_r001_n11x11` en service
est celui de 03:33 (amplitude 1,16 mm, avant bas de 0,86 mm) ; Z sauvé 0,075
d'avant la panne, à refaire. Thomas a imprimé SILLAGES dessus à 03:35
(résultat non lu). Pour itérer vite sur les vis : `KCTRL_SCREWS_ONLY`
(quatre `PROBE` aux positions des vis, contacts bruts hors rampe du firmware,
tours en huitièmes, lit gardé chaud), installée le 11 à 20:45, machine à
l'arrêt ; première exécution réelle à observer. Doc 77. Rien d'autre n'est
installé : les PR #53, #54, #55 (points 4 et 2 du flux quotidien) restent à
déployer sur accord, entre deux impressions.

10 septembre, 23:30. **Points 2 et 5 traites ; PR #53 (point 4) et la
PR du point 2 ouvertes, rien de deploye.** Toujours pendant que Thomas
imprime (lectures seules). Point 2, branche
`feat/appariement-automatique-des-bobines` sur la branche du point 4 :
`kctrl_slot_map.py` publie `match` / `match_notes` / `match_ok` (chaque
filament declare par le fichier apparie sur la bobine chargee de meme type
et meme couleur, exactement, regle des groupes de releve du firmware ;
bobine deja juste gardee ; identiques interchangeables ; la plus proche
nommee dans le refus) et la commande `KCTRL_MATCH` (`CHECK=1`, `FILE=`,
`SKIP=`, garde impression) qui ecrit les filaments utilises dans la table
avec les deux commandes de `KCTRL_SLOT`. `START_PRINT` lit `match` au rendu
avant la table, refuse au rendu si le filament de depart n'a pas de bobine,
emet `KCTRL_MATCH STARTING=1` apres l'alignement et avant toute chauffe ;
`MATCH=0` et `TOOL=` gardent l'ancien comportement. 47 tests, suite a 1274
verts, 2 rouges preexistants. Doc 75, ADR-062. Point 5, lectures seules :
`auto_refill: 1`, chaine capteur de tete -> `runout_gcode` ->
`BOX_CHECK_MATERIAL_REFILL` -> `BOX_MODIFY_TN` -> `T` rejoue, prouvee une
fois au journal (5 septembre 15:22:18 -> 15:22:26, T1A -> T1B) ; aucune
paire de releve ce soir (chaque bobine seule dans `same_material`) ;
procedure pour la provoquer (deux bobines meme matiere meme couleur,
impression sans valeur) dans le doc 76, rien a deployer. Deploiement des
deux PR ensemble, entre deux impressions, sur accord : doc 74.
Reste : contacts bruts captures par les macros de mesure ; PR #54 (nom de
sauvegarde unique) a fusionner.

10 septembre, 22:05. **Point 4 ecrit et teste, PR #53 ouverte, pas
deploye.** Sur le « GO pour tes recommandations », pendant que Thomas
imprime (aucune action machine, lectures seules). Verifie au journal : les
deux demarrages du soir (19:48, 20:24) font une purge stock et une ligne
d'amorce, `z_down`/`z_restore` a 20,036 des deux cotes ; le `0,8` de la
routine de fin est efface au fichier suivant ; Thomas a enregistre le Z
lui-meme (`KCTRL_Z_SAVE`, 0,065, 20:15). Branche
`feat/changement-outil-a-la-temperature-du-fichier` (2b4b143) : module
Klipper `kctrl_tool_change.py` qui reprend `T0..T15` du module compile
(tolere les absents), refuse net avant la commande stock (emplacement vide,
unite absente, filament non declare, table sans entree, fiche illisible),
aligne la fiche matiere sur la temperature du fichier (premiere couche ou
courante), puis apres la commande stock hors demarrage : `M400`, pause si
la tete est vide, cible remise a la valeur du fichier. `KCTRL_TOOLS` montre
ce que fera chaque filament. `kctrl_slot_map.py` lit le bloc Orca en queue
de fichier et publie `job_temps`, `job_types`, `job_colours`, `job_names`
(base du point 2). Section `[kctrl_tool_change]` dans le cfg du demarrage.
24 + 7 tests, suite a 1227 verts, 2 rouges preexistants. Doc 74, ADR-061.
**Deploiement a proposer entre deux impressions** (`print_stats.state` ni
`printing` ni `paused`) : copier `kctrl_tool_change.py` et
`kctrl_slot_map.py` dans `/usr/share/klipper/klippy/extras/`, le cfg dans
la config, sauvegardes, puis `/etc/init.d/S55klipper_service restart`
(module Python : le service, pas `FIRMWARE_RESTART`), verifier la ligne
`kctrl_tool_change: wrapped` au journal et `KCTRL_TOOLS`. Ensuite : point 5
(releve auto, a provoquer sur une impression sans valeur), point 2
(appariement couleur + matiere depuis Mainsail), a-cotes (contacts bruts
captures par les macros de mesure, nom de sauvegarde unique dans
`kctrl_mesh.py`).

10 septembre, 12:35. **Deploye et applique, sur le « tu peux appliquer la
PR » de Thomas.** Reponses donnees avant d'agir : pas de nouvelle mesure du
plateau (elle ressortirait avec la meme rampe ; les 169 touches brutes du
matin se recoupent a 0,04 pres aux 19 points doubles) ; la pente
avant/arriere est reelle et progressive (0,18 entre les vis, 0,22 bord a
bord, plateau plus bas a l'avant), un maillage l'absorbe, le profil
enregistre l'effacait. Deploiement 12:30-12:31 : sauvegardes
`.kctrl-bak-20260910-123029` des trois cfg, copies aux md5 du depot, Klipper
redemarre a 12:30:53, pret a 12:31:27, aucune erreur de configuration,
`_KCTRL_PURGE_MARK` et `_KCTRL_PURGE_REPORT` absents, `_KCTRL_PURGE_BALL` et
`_KCTRL_PRIME_LINE` presents, plus aucun « standby » dans les filets. Profil
a 12:32:54 : `KCTRL_MESH_APPLY` en deux etapes (120 points, pas de 0,079
chacune, zero garde en X150 Y150), profil vivant identique au fichier
reconstruit a 1e-6, ecrit dans `printer.cfg` (ligne 504). Sauvegarde du
profil precedent dans `kctrl-mesh-backups/` : les deux etapes ont recu le
meme nom `…-123254.json` et la seconde a ecrase la premiere ; la matrice
d'avant est dans `experiments/2026-09-10-mesh-brut-sans-rampe/profil-actif-avant.json`
et dans `printer-20260910_123129.cfg` (a corriger dans `kctrl_mesh.py`,
compteur ou microsecondes dans le nom). Apres redemarrage le profil actif est
`default` : normal, `START_PRINT` charge `k1_p001_t055_r001_n11x11` lui-meme
pour un plateau a 55. `save_config_pending` revient a chaque demarrage a
cause de `[auto_addr] mb_addr_table_uniids` (journal 12:31:27) : banniere
permanente, jamais SAVE_CONFIG. Machine : `standby`, chauffes a zero, Z
vivant 0. Prochain geste de Thomas : carre 280x280 a 55, Z en direct ; puis
`KCTRL_Z_SAVE PROFILE=k1_p001_t055_r001_n11x11 Z=<valeur>` apres
l'impression. Sur la machine : pas de `bash` ni de `sftp-server` (`sh -s`,
copie par `cat | ssh`).

10 septembre, 12:15. **Cube fini a 11:43 ; le demarrage ne poussera plus
qu'une purge et une ligne (ecrit, teste, pas deploye) ; le maillage est faux
parce que le firmware incline chaque mesure.** Sur le cube de 11:15 Thomas a
vu deux purges (200 puis 190) et deux lignes (lente puis dense) : la purge
stock du `T{position - 1}` etait deja complete, et notre chaine de complement
(254 mm a 190) datait d'avant le `T` ; la ligne stock `CX_PRINT_DRAW_ONE_LINE`
se trace a chaque demarrage normal (`can_break_flag` vaut 3 apres tout `M109`).
Branche `fix/demarrage-une-purge-une-ligne` : le demarrage ne pousse plus rien
lui-meme, une seule ligne (la notre), `_KCTRL_PURGE_BALL` garde en manuel
(ADR-060). Les macros de mesure ont refuse Thomas apres le cube (« requires
standby », six fois de 11:43 a 11:49) : l'etat reste `complete` apres une
impression ; elles ne refusent plus que `printing` et `paused`. Maillage : le
micrologiciel ajoute a chaque mesure une rampe de 0,10 mm du premier rang au
dernier avant d'enregistrer le profil (document 73) ; les quatre quarts, tous
mesures de l'avant vers l'arriere, empilent deux rampes : profil en service
avant −0,18 / arriere −0,17, contacts bruts avant −0,28 / arriere −0,07, d'ou
la buse trop loin a l'avant et trop pres a l'arriere. Reconstruction depuis
les 169 contacts bruts du journal prete dans
`experiments/2026-09-10-mesh-brut-sans-rampe/` (deux fichiers pour
`KCTRL_MESH_APPLY`, pas de 0,079 chacun). Le Z regle sur le cube (+0,180) a
ete remis a zero par l'interface a 11:43:08 (`Z_OFFSET_APPLY_PROBE`, sonde
inchangee a 0) ; `save_config_pending` est leve, **ne jamais presser
SAVE_CONFIG**. Vis : le rapport du matin lisait la grille aplatie (0,077 mm
d'ecart vu, 0,177 reel, arriere plus haut que l'avant). 1196 tests verts, les
deux rouges preexistants inchanges. **Rien n'est deploye ni applique** :
attend le « go » de Thomas pour (1) copier les trois cfg et redemarrer
Klipper, (2) appliquer le profil reconstruit, puis carre 280x280, Z en direct,
`KCTRL_Z_SAVE` apres l'impression.

10 septembre, 11:25. **Premiere observation reelle : le CFS a charge a la
temperature du fichier.** Cube `_Cube_PLA_24m21s.gcode` lance par Thomas a
11:15:02 (fichier a 190 / 55). `START_PRINT` a ecrit 190 dans la fiche `00001`
a 11:15:03 (200/200 -> 190, base modifiee a cette seconde), puis chauffe,
palpage (fenetre 105 C), fenetre de chargement ouverte a 205 C ; le chargeur a
demande `get next material temp: 190` a 11:17:32 (chargement) et 11:18:27
(purge), filament a la tete a 11:18:27, purge stock finie a 11:18:56,
complement de 120 mm a 190 C, ligne d'amorce a 11:20:02, impression partie a
11:20:09. Nuance mesuree : la purge stock chauffe a `flush_temp: 200`, pas 190.
Journaux du 5 au 10 septembre : fiche 220 -> purge 220, fiche 200 -> purge 200,
fiche 190 -> purge 200 ; la purge suit la fiche avec un plancher a 200 (origine
du plancher non isolee ; le G-code dit `filament_flush_temp = 0`). Sous le
filet (205), sans effet pour un PLA a 190 ; un fichier sous 185 C ferait
refuser la purge par le filet, a traiter si un tel fichier arrive. Thomas
regle le Z en direct sur la premiere couche (0,14 -> 0,03 a 11:25) ;
sauvegarde `KCTRL_Z_SAVE PROFILE=k1_p001_t055_r001_n11x11 Z=<valeur
affichee>` apres l'impression, jamais pendant. Bruit connu sans effet :
`Unknown command:SET_HOTEND_FAN` au depart (docs/70), `Error: no response`
toutes les 11 s (balayage d'adresses du bus 485, present toute la journee).

10 septembre, 11:10. **Alignement deploye sur la machine et prouve.** Sur le
« deploie » de Thomas : sauvegardes `.kctrl-bak-20260910-1106xx` des trois
fichiers, copie (sommes md5 identiques au depot), service Klipper redemarre a
11:06:44, pret a 11:06:49, machine restee a l'arret, chauffes a zero.
`KCTRL_MATERIAL_ALIGN` verifie en direct : `00001` a 200 -> « deja a 200 C,
rien ecrit » ; `000001` a 205 -> fichier a 205/205 ; retour a 200 -> 200/200 ;
fiche `00042` -> refus net. Rien de tout cela n'a touche au materiel. Le flux
quotidien vise par Thomas est consigne dans `GOALS.md` (precisions du
10 septembre) avec l'etat de chacun de ses six points ; pas en place : le
choix des bobines dans Mainsail, le multi-matiere en cours d'impression a la
temperature du fichier, la releve automatique jamais observee.

10 septembre, 11:00. **Le depart aligne lui-meme la fiche matiere sur le
fichier.** Reponse a « impossible de bypasser le CFS ? » : non. Deux faits
mesures : le chargeur relit `material_database.json` a chaque chargement
(fiche corrigee le 9 a 00:32, 27 chargements a 200 des 13:17 sans
redemarrage) et le micrologiciel la reecrit a chaque **allumage** seulement
(les deux retours a 220 tombent sur les deux demarrages a `uptime` 25 s et
22 s ; les redemarrages Klipper ne touchent a rien ; la base est une reponse
du cloud Creality, `reqId` date 2020 et `result.version` qui change d'un
allumage a l'autre). Nouvelle commande Python
`KCTRL_MATERIAL_ALIGN MATERIAL= TEMP=` dans `kctrl_slot_map.py` : ecrit
`EXTRUDER_TEMP` dans les deux cles de la fiche de l'emplacement a charger,
ecriture atomique, relecture, refus si ca ne colle pas. `START_PRINT` l'appelle
en premiere commande, avant toute chauffe ; le refus « fiche trop chaude »
disparait, le refus « fiche inconnue » et le filet (refus a +15) restent.
Limite : le changement de bobine en cours d'impression passe encore par le
`cmd_T` d'origine. Section 8 du document 67. 1193 tests verts, les deux rouges
preexistants inchanges. **Pas deploye** : attend le « deploie » de Thomas.

10 septembre, 10:25. **Plateau remis a niveau et mesh 11x11 refait**, par
Thomas depuis l'ecran/Mainsail, moi en lecture : vis a 0,08 mm d'ecart apres
trois passes de `KCTRL_BED_SCREWS` (le plateau garde un voile de 0,14 mm hors
plan, que le mesh absorbe) ; `k1_p001_t055_r001_n11x11` reacquis a 09:52,
quatre quarts recolles sous 0,035 mm, ecrit dans `printer.cfg`, forme en dome
(centre haut, bords a -0,2 mm). **Le zero Z du profil vaut encore 0,14 et n'a
pas ete remesure** : carre 280x280 puis `KCTRL_Z_SAVE` avant toute impression
qui compte.

10 septembre, 10:06. **Impression bloquee cinq minutes dans le chargement CFS,
sortie par arret d'urgence.** Cause : la machine a redemarre a 08:44 et le
micrologiciel a reecrit `material_database.json` (Generic PLA de retour a
220) ; le plafond de chargement de `START_PRINT` a ramene le 220 a 205, et le
chargeur, qui attend la temperature qu'il demande, a redemande 220 chaque
seconde sans fin, annulation coincee derriere. Le « abaisser au lieu de
refuser » du 9 septembre etait une erreur de modele. Corrige sur la branche
`fix/cfs-temperature-chargement`, **pas encore deploye** : `START_PRINT` lit la
fiche matiere de l'emplacement avant de chauffer et refuse net si elle depasse
`EXTRUDER_TEMP + 15` (message avec la commande de correction) ; la fenetre
refuse au lieu d'abaisser ; `kctrl_slot_map` publie `material_temp`. Base
recorrigee a 10:19 (`00001 -> 200`). Section 7 du document 67. Deux tests
etaient deja rouges avant ce travail (`test_cfs_direct_owner_offline_v1`,
`test_job_lifecycle_offline_v1`), non touches.

10 septembre, 02:23. Impression de 01:45 annulee par Thomas (premiere couche
ratee, plateau plie). Campagne de resonance refaite a froid a sa demande :
X `ei` 42,8 Hz, Y `mzv` 47,0 Hz, courroies a 44,3 Hz toutes les deux — a moins
d'un demi-hertz du 8 septembre. Valeurs vivantes et fichier inchanges
(`ei 42,6` / `mzv 46,6`), `printer.cfg` remis depuis sa sauvegarde apres
l'ecriture parasite de `SHAPER_CALIBRATE`. Document 72.

10 septembre, 01:52. Impression reelle lancee par Thomas depuis Mainsail apres
`KCTRL_SLOT SLOT=T2D TOOL=T1B` : chargement sans coupe, purge, ligne d'amorce,
premiere couche en cours. Le `T1` du fichier (ligne 275) a pris le chemin
« meme outil » (`last_cmd = T2D`) sans bouger la tete. Reste en memoire un
`z_down 20.087` non rendu (P1 de l'audit 70), sans effet sur un mono-filament.

Constat de Thomas pendant la premiere couche : la plaque du plateau a ete pliee
par un incident de la nuit, la buse se bouchait, il a ajoute ~+0.28 mm en direct
(`homing_origin Z` = 0.415 contre 0.14 sauve pour le profil
`k1_p001_t055_r001_n11x11`). Ce reglage en direct n'est pas persiste : le
prochain depart reappliquera 0.14. A faire avant toute autre impression :
inspecter la plaque, refaire entierement le mesh a 55 C, puis remesurer le zero
Z (`KCTRL_Z_SAVE`). Le journal ne montre aucun mouvement en Z negatif accepte ;
l'origine mecanique de la deformation n'est pas etablie.

Nuit du 9 au 10 septembre, 01:20. Le correctif du changement d'outil est
**eprouve** : au depart de 00:51 la coupe est arrivee au debut de la sequence
et non plus au milieu, `z_down move_z: 0.8` contre `44.027` la veille, aucun
`Move out of range` pendant `START_PRINT`, et la sequence est allee au bout
jusqu'a la premiere couche. Premier depart complet depuis que le probleme
existe.

Ce depart a ete arrete par autre chose : `key841`, le capteur de coupe n'a pas
vu la lame revenir apres cinq essais. Defaillance **intermittente** — le cutter
a refonctionne deux fois ensuite sans que `box.cfg` change. Non expliquee.

Une seconde corruption Z a suivi a 01:07, provoquee par une relance depuis
l'ecran alors que le CFS avait deja fait son `box_resume_extrude` : deux
reprises superposees, `record_z_pos` appele deux fois a 24 ms d'intervalle,
-43,00 mm. Ce n'est pas `START_PRINT`. Regle : un seul chemin de reprise.

Thomas a annule. Machine `cancelled`, chauffes a zero, tete vide, et la table
des bobines est **vide** : il faut `KCTRL_SLOT SLOT=T2D TOOL=T1B` avant toute
relance, sinon `START_PRINT` refuse.

Un audit independant a tourne en parallele et a rendu
`docs/70-audit-independant-sequence-demarrage-v1.md` — 320 lignes, sept
dangers classes, sources Klipper et Creality citees. Sa priorite P1 designe la
cause de fond des `Move out of range` : l'accumulateur Z n'est jamais rendu
avant de sortir du bloc CFS. Rien de ce tableau n'est encore applique.

Defaut assume de `_KCTRL_PRIME_LINE` : montee du debit **et** de la vitesse
ensemble, donc section par trait en baisse (0,133 mm2 contre 0,150 stock). La
ligne est plus fine que la stock trait par trait. Le zero Z n'est pas en cause,
`homing_origin Z = 0.14` est bien applique.


Nuit du 9 au 10 septembre. La sequence de demarrage a ete prise en flagrant
delit et corrigee. Deploye sur la machine, pas encore eprouve par une
impression.

**Pourquoi une impression se figeait pour de bon.** Le 9 a 23:42, file G-code
bloquee, annulation ignoree, sortie seulement par redemarrage de Klipper. Le
trancheur ne pose qu'une commande outil et la met *apres* le bloc de
demarrage - ligne 275 du fichier, douze lignes sous son `START_PRINT`. Quand
elle s'executait, le module CFS compile ecrivait `cmd_T last_cmd=None,
get_fialment_sensor_detect()=True` puis `move_to_cut`. `last_cmd` est l'outil
que le CFS croit charge, et rien de ce que `START_PRINT` appelait avant ne le
renseigne, `BOX_EXTRUDE_MATERIAL` compris. Le module voyait du filament sans
pouvoir l'attribuer, concluait qu'une bobine etrangere devait sortir, coupait,
reinserait, repurgeait, puis restaurait un Z releve avant que notre purge ne le
deplace : `Move out of range: 185.500 291.500 -18.951`. Ce refus n'est pas
rattrape dans le module compile, et la file ne repart jamais.

C'est ce qui explique la sequence absurde que l'operateur decrivait depuis deux
jours : palpation, purge, trait de purge, **puis** coupe et retrait de la
bobine, puis reinsertion et nouvelle purge, puis blocage. La coupe n'a
effectivement rien a faire la, et elle n'y etait que parce que le changement
d'outil arrivait trop tard.

**Correctif.** `START_PRINT` emet lui-meme le changement d'outil, tete encore
vide, apres `BOX_MODIFY_TN` et avant tout chargement. La meme `cmd_T` prend
alors son autre branche : pas de coupe, chargement normal, `last_cmd`
renseigne. Le `T` du fichier retombe sur le meme outil et ne fait plus rien. Le
litteral emis est l'index du fichier, pas le nom logique : le firmware decode
positionnellement.

**Le routage `T1B -> T2D` est correct et n'a jamais ete en cause.** Le fichier
ecrit `T1`, le firmware le decode en `T1B` logique, `Tnn_map` route ce logique
vers le physique `T2D`. C'est exactement la table de l'ecran Creality.
L'en-tete du fichier confirme la lecture de l'operateur :
`filament used [mm] = 0.00, 62803.00`, filament 1 mort, filament 2 pour tout le
travail.

**La ligne d'amorce est desormais possedee.** `CX_PRINT_DRAW_ONE_LINE` ne trace
aucune ligne sur un demarrage normal : tout ce qui dessine dans
`custom_macro.py` est sous `if self.pheaters.can_break_flag == 3`. Les trois
cordons a Z 0.30 qui se sont soudes au plateau etaient sa reprise sur rupture.
L'appel stock reste pour la retraction, la chauffe et la remise a zero du
drapeau ; `_KCTRL_PRIME_LINE` trace la ligne, toujours, a Z 0.36 au lieu de
0.30, a 150 mm/s au lieu de 50, en trois passes, 26.6 mm de matiere au lieu de
10 dans la meme duree de 3.2 s. Tout est en `variable_`, reglable a chaud.

Etat de la machine au 10 septembre, 00h : `k1-control-owned-start-print-v2.cfg`
deploye (md5 `3ca58a94014711baab93702d50dab0c7`), sauvegarde
`*.kctrl-bak-20260910-toolfix`, Klipper relance, `klippy: ready`,
`print: standby`, chauffes coupees, CFS `connect`, table des bobines intacte
(`T1B -> T2D`). **Du filament est reste dans la tete** apres le blocage : le
capteur de tete voit `True`. Au prochain demarrage, le changement d'outil
desormais emis tot le verra et le coupera - au bon moment cette fois, avant
tout chargement, et le cutter repare passe en 1,5 s.

Reste ouvert, non fait : aucune impression n'a tourne avec ce demarrage. Le
garde Z de la zone CFS est ecrit mais ni commite ni deploye, et deux de ses
tests sont rouges parce qu'ils visent un Y hors de sa zone declaree. Deux
autres tests rouges preexistent, sans rapport :
`test_cfs_direct_owner_offline_v1` et `test_job_lifecycle_offline_v1`.

---


Last updated: 2026-09-09

Journee du 9 septembre. Deux pannes, deux causes distinctes, les deux corrigees
et chargees sur la machine.

**La temperature de chargement est reglee, et c'est prouve.** Le journal du
9 septembre dit `get next material temp: 200` et `flush_temp: 200` a trois
reprises. La correction de `00001 Generic PLA` de 220 a 200 dans
`material_database.json` est ce qui l'a fait. Le `220` qui reste dans le journal
vient du profil filament eSUN de Thomas dans Orca, pas de la machine :
`nozzle_temperature_initial_layer = 190,220`, et le travail part sur le
deuxieme filament. C'est le profil Orca qu'il faut changer pour imprimer plus
froid. Voir document 67.

**La mauvaise bobine chargee au depart : cause trouvee, correctif pose.**
`START_PRINT` resolvait la bobine sur `T1A` en dur. Le fichier du matin declare
deux filaments et n'imprime qu'avec le second (une seule ligne `T1`). Il a donc
charge et purge le Geeetech noir de T1B pour un travail qui voulait l'eSUN de
T2D, puis le `T1` du fichier est devenu un changement d'outil en plein
demarrage, qui a echoue sur `macro_box_extrude_err`. `kctrl_slot_map` lit
maintenant le premier `Tn` du fichier en cours et publie sur quel des seize
filaments le travail demarre ; `START_PRINT` resout ce filament la. Le
parametre `TOOL_INDEX=` permet de l'imposer. Voir document 68.

Mesure faite le 9 septembre et qui tranche la question des seize bobines :
`BOX_MODIFY_TN` **fusionne** dans `tnn_map`, il ne la remplace pas. Ecrire une
paire laisse les quinze autres intactes. Un travail 4x4 ne perd donc pas sa
table quand le demarrage reecrit l'emplacement sur lequel il part.

Etat de la machine au 9 septembre : les trois fichiers sont charges et verifies
par empreinte (`kctrl_slot_map.py`, `k1-control-owned-start-print-v2.cfg`,
`k1-control-probe-temp-guard-v1.cfg`), Klipper redemarre, `klippy: ready`,
`etat: standby`, la table des bobines intacte. Sauvegardes
`*.kctrl-bak-20260909-153757`.

Preuves faites sur la machine, sans imprimer : sur le fichier reel du matin,
`KCTRL_MAP` repond `filament 2 (T1B) -> T2D <== charge au depart` — exactement
la bobine qui manquait. Et le plafond de chargement, fenetre ouverte a 100 C :
`M104 S220` donne une cible de `100,0` avec le message qui l'annonce, fenetre
fermee il donne `220,0`. Il abaisse, il ne refuse pas.

**Ce qui n'est pas prouve** : aucun depart reel n'a tourne avec le correctif.
Il reste a lire dans le journal du prochain depart la banniere
`filament 2 du fichier (T1B) -> emplacement T2D`, `get next material temp: 200`,
et aucun changement d'outil entre l'amorce et la premiere couche.

Ajout du 9 septembre au soir, sur question de Thomas — un fichier a dix-huit
bobines, des emplacements T3C et T4A, un CFS de plus branche plus tard :

- le CFS s'arrete a **seize** emplacements, quatre unites de quatre. Dix-huit
  filaments ne peuvent pas s'imprimer d'un bout a l'autre. Les numeros au dela
  de seize sont maintenant lus comme tels et refuses, plus ramenes dans
  l'intervalle ;
- les entrees T3x et T4x sont deja dans `tnn_map` ; `KCTRL_SLOT SLOT=T3C
  TOOL=T1B` les associe sans passer par l'ecran. Ce qui manque tant que
  l'unite n'est pas branchee, c'est la bobine, pas la ligne de table ;
- une unite absente ne se dit plus « emplacement vide » : les deux rendent
  `-1`, et le remede n'est pas le meme ;
- **`KCTRL_CHECK`** : nouveau controle avant impression. Il lit le fichier en
  entier — 1,33 s pour 5,5 Mo — et dit, pour chaque filament reellement
  utilise, l'emplacement vise et son etat. `START_PRINT` ne charge que le
  filament de depart ; tout le reste passe par le `cmd_T` d'origine, qui
  echoue en plein milieu d'une impression. Prouve en direct sur trois fichiers
  le 9 septembre, dont un synthetique a dix-huit filaments.

Toujours ouvert et prioritaire apres ca : refaire le zero Z, puis l'avance de
pression.

Soiree du 8 septembre, apres la campagne : la hotend a lache — fils dessoudes,
chauffage commande a fond sans aucune montee. Thomas l'a remplacee par une piece
identique. Les resonances n'ont **pas** ete refaites, a raison : une hotend
identique ne change ni la masse ni la raideur de la tete. Le PID de la buse a
ete refait (`PID_CALIBRATE TARGET=220`) et ecrit a la main dans `[extruder]` :
`Kp 20,695 / Ki 1,533 / Kd 69,844` contre `25,013 / 2,566 / 60,966`. Sauvegarde
`printer.cfg.bak-avant-pid-20260908-233200`. Redemarrage fait a 23:41, valeurs **actives et verifiees** (PID, plus
`ei 42,6` / `mzv 46,6`). La table des bobines a survecu : `T1A -> T1B`.
Avance de pression laissee a `0,04` et zero Z laisse a `+0,05 mm`, sur
decision de Thomas. La machine est prete a imprimer. Voir document 66.

Appliqué le 8 septembre à 22:43, sur accord de Thomas : `ei 42,6 Hz` sur X et
`mzv 46,6 Hz` sur Y, en direct par `SET_INPUT_SHAPER` et à la main dans le bloc
`#*#` de `printer.cfg` (sauvegarde `printer.cfg.bak-avant-application-20260908-224352`).
Attention : `save_config_pending` est à `true`, Klipper garde en mémoire les
`ei 55.8` préparés par `SHAPER_CALIBRATE` ; un `SAVE_CONFIG` écraserait
l'édition manuelle et redémarrerait la machine. Le zéro Z et l'avance de
pression ont été refaits par Thomas lui-même.

Résultat de la campagne du 8 septembre, 22:10-22:25, après remplacement de la
buse et de l'extrudeur. Les quatre balayages ont tourné, les deux axes ont bien
été mesurés séparément. **Rien n'a été appliqué.** Y est nettement meilleur :
`mzv 46,6 Hz`, zéro vibration, accélération admissible `6 397` contre `4 500`.
X reste le point faible : `ei 42,6 Hz` et `22,3 %` de vibrations, contre
`24,7 %` le 2 septembre — le remplacement ne l'a pas réglé, aucun filtre ne
descend sous `12 %`. Courroies équilibrées, pic `44,7 Hz` des deux côtés.
Attention : `SHAPER_CALIBRATE` a écrit `ei 55.8` sur les deux axes dans le bloc
`#*#` — c'est la valeur de Y recopiée sur X, fausse de `13,2 Hz`, et elle
deviendrait active au prochain redémarrage. Les valeurs vivantes en mémoire
sont encore celles du 2 septembre. Sauvegarde :
`printer.cfg.bak-avant-resonance-20260908-221021`. Décision en attente de
Thomas. Voir document 65.

Toujours ouvert : la buse a changé, donc le zéro Z et l'avance de pression
(`0,044`) sont à reprendre avant les prochaines impressions.

Priorité du 8 septembre : la tête d'impression a été modifiée, les mesures de
résonance sont donc à refaire. La campagne est **préparée et validée, pas
lancée** — Thomas bricole encore sur la machine et on se recale avant de
mesurer. Un seul lancement,
`scripts/run-k1-control-resonance-campaign-v1.ps1`, une vingtaine de minutes :
les deux axes réellement mesurés chacun, les deux courroies séparément, les
cinq filtres évalués hors ligne, comparaison avec le 2 septembre, rien
d'appliqué. L'analyseur a été passé sur les CSV du 2 septembre et les reproduit
au dixième près (`ei 40,2 Hz / 24,7 %` sur X, `mzv 39,0 Hz / 0,0 %` sur Y).

À savoir : le calibrage de la machine a tourné ce soir à 21:47 depuis l'écran.
Il n'a mesuré **qu'un seul axe** — les deux CSV ont la même empreinte
`bd083f5c…` — et a écrit `ei 56.2` sur les deux axes dans le bloc `#*#`,
effaçant la série du 2 septembre. Ne pas le relancer depuis l'écran. Notre
campagne échoue explicitement si les deux axes rendent le même fichier.
Question ouverte et bloquante pour la suite : **ce qui a été changé sur la
tête**. Si la partie chaude ou la géométrie ont bougé, le zéro Z et l'avance de
pression (`0,044`) sont à reprendre aussi. Voir document 64.

Priorité du 5 septembre, fin de journée : le blocage de départ
`220 C / plafond 105 C` est corrigé à sa vraie source, dans le garde de
palpage. Une cible buse au-dessus du plafond est désormais coupée et annoncée
au lieu d'interrompre la séquence ; la même macro le faisait déjà pour une
température au-dessus du plafond. Trois départs s'étaient arrêtés au même
octet, à 16:21, 16:43 et 17:47, le dernier sur le fichier original relancé
depuis l'écran. Correctif posé sur la machine, `FIRMWARE_RESTART` fait, prouvé
à froid : cible `220 C` debout, buse `75,5 C`, la fenêtre s'ouvre sans erreur
et rend la cible à zéro. Aucun mouvement, aucun contact, aucune impression
lancée. La protection est intacte : `M104` et `M109` au-dessus du plafond
restent refusés pendant la fenêtre, la buse est toujours ramenée sous le
plafond avant le contact. Le capteur de tête voit encore du filament laissé par
les purges avortées : essuyer la buse à la main avant de relancer (ADR-045).
Voir document 63 et ADR-059.

Le correctif du matin (profil Orca `Copie`, retrait de `G28` et
`T[initial_no_support_extruder]`, copie `_KCTRL-fixed.gcode` sur la K1) reste
en place et reste utile — il évite une purge et un référencement inutiles — mais
il n'est plus la condition du démarrage. Voir document 62.

Mise à jour prioritaire : le popup de correspondance des filaments n'avait pas
disparu, il n'avait jamais été appelé. Il appartient aux surfaces Creality —
écran tactile, application, page web — et dix-neuf impressions sur vingt sont
parties de Fluidd ou de Mainsail, qui ne l'ont pas. Le firmware analyse pourtant
chaque fichier tranché et propose déjà la correspondance : `types : PLA;PLA;PLA;PLA`,
`colors : #000000;#ffffff;#ff0000;#0080ff`, puis `T1A=T1A T1B=T1D T1C=T2A T1D=T2B`.
Il l'applique par `BOX_MODIFY_TN`, qui écrit `Tnn_map` dans `tn_data.json`.
Second verrou : Klipper ne publie pas cette table, donc `START_PRINT` ne pouvait
pas lire la réponse. Un objet en lecture seule, `kctrl_slot_map`, la publie
désormais ; `START_PRINT` résout l'emplacement par `map["T1A"]` et refuse de
démarrer si la table est illisible, au lieu de repartir sur `T1A` en silence.
La variable `kctrl_slot` est supprimée : une seule table, trois écrivains — le
popup, le rechargement automatique, `KCTRL_SLOT`. Vérifié à froid le 2 septembre,
aucune impression lancée. Voir doc 55 et ADR-056.

Mise à jour prioritaire : la chaîne de calibration est autonome et le plateau a
atteint son plancher mécanique. Deux commandes suffisent désormais et Thomas les
lance seul depuis un panneau Mainsail dédié : `KCTRL_BED_SCREWS` mesure le plan
en vingt-cinq contacts et sort la correction de chaque vis en huitièmes de tour,
`KCTRL_MESH_CALIBRATE` acquiert le `11 × 11` en quatre quadrants, fusionne,
normalise au point de palpage et recharge. La fusion vit dans un module Klipper,
`kctrl_mesh`, parce qu'elle demande du calcul matriciel et une écriture fichier
qu'une macro Jinja ne sait pas faire, et parce que `SAVE_CONFIG` est interdit sur
cette machine.

Le plateau est passé de `0,262` à `0,114 mm` d'inclinaison entre vis. Le reste
est un voile de la tôle mesuré trois fois à `0,15 mm`, invariant en amplitude
comme en forme : aucune vis ne le corrige, le réglage mécanique s'arrête là et le
maillage prend le relais. Les positions réelles des quatre vis ont été relevées
sur la machine et sont asymétriques. Voir ADR-047.

Risque matériel ouvert : une perte de pas Z de `2,78 mm` a été détectée et
refusée par le firmware pendant une acquisition. Non reproduite sur quatre tours
de contrôle, non corrigée, l'accès à l'entraînement demandant un outillage
indisponible. Non bloquant tant que le contrôle de fin de maillage la rattrape,
mais aucune protection équivalente n'existe pendant une impression. Voir ADR-048.

Mise à jour prioritaire : la soirée du 2 septembre a montré deux fragilités du
même genre, et les deux sont corrigées. L'éditeur de maillage ne s'affichait
plus — un vrai saut de ligne dans une chaîne JavaScript, donc un module jamais
exécuté, une page vide et un serveur qui répondait pourtant `200`. Il n'était
pas non plus un service : chaque coupure le laissait mort. Il l'est désormais,
`/etc/init.d/S58k1_control_mesh_editor`, et `Ouvrir-Editeur-Maillage-K1-Max.cmd`
ouvre la page d'un double-clic. Une garde de syntaxe couvre la page dans la CI,
qui ne la voyait pas.

Et `Tnn_map` s'efface avec la machine : après un arrêt d'urgence, le fichier ne
contenait plus que `base_data`, donc toute impression lancée depuis Mainsail
était refusée par le garde posé la veille. `START_PRINT` retient maintenant le
dernier emplacement choisi et le rejoue en le disant, `KCTRL_SLOTS` montre la
même résolution avant le lancement. Voir ADR-058.

Mise à jour prioritaire : le maillage se retouche à la main, point par point,
depuis une page servie par l'imprimante sur le port `7130`. On clique un point,
puis `+` ou `−` le corrige d'un pas choisi entre 0,005 / 0,010 / 0,020 /
0,050 mm — maintenir la touche élargit le pas par multiples entiers. `Maj+clic`
étend la sélection à tout un rectangle, `Ctrl+clic` ajoute ou retire un point,
et `+` / `−` déplacent alors toute la sélection d'un coup, en tout ou rien : si
un point ne peut pas encaisser la correction, aucun ne bouge. Un bouton réduit
la sélection à sa couronne, la forme sous laquelle les défauts de bord se
présentent. Un double-clic ouvre la saisie pour taper la valeur, sur cette
cellule seulement. La surface se redessine, un bouton enregistre. Aucune
écriture ne passe par le serveur : il dépose la matrice et `KCTRL_MESH_APPLY`
valide, sauvegarde puis persiste, donc la mémoire de Klipper et `printer.cfg`
ne peuvent pas diverger. Chaque enregistrement laisse la matrice précédente
horodatée à côté de `printer.cfg`, et ce fichier est lui-même rejouable. Chaîne
vérifiée de bout en bout sur la machine, matrice finale identique bit à bit à
celle de la calibration. Une retouche par zone existe en parallèle pour les
défauts de bord. Voir ADR-050 et ADR-052.

Correctif retiré le soir même : le capteur de filament de tête n'est plus
réarmé au démarrage. `END_PRINT` retire le filament par le cutter, donc le
capteur se vide à chaque fin normale et déclenchait une pause runout après la
dernière couche, buse à `140 °C`, sans rien à reprendre. Ce que l'ADR-049
prenait pour un oubli du CFS est une précaution. La détection de fin de bobine
attend la reprise en main de `END_PRINT`. Règle retenue : armer une protection
sans posséder la séquence qui doit la désarmer transforme une fin normale en
incident. Voir ADR-051.

Mise à jour prioritaire : le chargement CFS du démarrage est corrigé. Une seule
poussée ne suffit pas. Le CFS épuise ses cinq tentatives internes, signale
`key836`, puis rend la main **sans faire échouer la séquence** ; la suite se
serait déroulée à vide et seul le garde de filament a arrêté l'impression. Pire,
l'erreur se verrouille : toute relance de `BOX_EXTRUDE_MATERIAL` est un no-op
muet tant que `BOX_ERROR_CLEAR` n'a pas été rejoué. Le pas matière fait
maintenant jusqu'à quatre tentatives, chacune précédée de son effacement
d'erreur, et se saute de lui-même dès que le capteur de tête voit du filament.
Le capteur de tête, que le CFS désactive pour charger et ne restaure jamais, est
réactivé après la purge : les impressions tournaient sans détection de fin de
bobine. Correctif vérifié au chargement, pas encore rejoué depuis un départ
complet. Voir ADR-049.

Verrou ajouté : la buse ne peut plus dépasser sa température de contact pendant
un palpage. `M104` et `M109` sont interceptés et refusent toute consigne
au-dessus du plafond tant que la fenêtre de palpage est ouverte, ce qui couvre
aussi les modules Creality compilés puisqu'ils passent par le dispatcher G-code.
Le contact est fixé à `100 °C` pour toutes les matières, jamais dérivé de la
température d'impression. Plafonner la consigne ne suffisait pas : une buse
laissée chaude par une purge manuelle ou un chargement avorté reste chaude
quand la fenêtre s'ouvre, et la trempe de vingt secondes ne la refroidit pas.
L'ouverture de la fenêtre coupe donc la chauffe et attend la descente réelle
sous le plafond avant d'autoriser le moindre contact. Relevé le 1er septembre
2026 avec la buse à `244 °C` et la consigne déjà revenue à zéro.

Mise à jour prioritaire : la voie CFS stock est rétablie et physiquement
qualifiée. Le blocage de trois semaines venait d'une garde applicative lisant
`box.cut_pos`, un champ qui ne reflète jamais le capteur du cutter, et dont le
retrait n'avait jamais été implémenté. Les trois inclusions propriétaires sont
passées en variante `disabled` dans `printer.cfg` et un cycle complet retrait
puis chargement a été exécuté et capturé : coupe réelle, rembobinage CFS,
chargement jusqu'à `box.T1.filament: A`, purge visible, filament inséré. La
machine peut produire. Voir ADR-044.

Règle contraignante ajoutée : aucune calibration ni palpage Z sans nettoyage
manuel de la buse confirmé par Thomas, ce qui impose le retrait préalable du
filament. Aucun substitut automatique n'existe. Voir ADR-045.

Défaut de température : la purge utilisait `flush_temp: 220` issu de
`Tn_extrude_temp` codé en dur dans `box.cfg`. **Traité le 2 septembre** : la clé
n'est pas modifiable à chaud, la valeur est descendue à `200` dans le fichier
avec redémarrage Klipper. Réserve PETG, il faut la remonter pour une session
PETG. Voir doc 54 et ADR-055.

Purge de démarrage, état arrêté le 2 septembre : les `140 mm` annoncés par
`box.cfg` ne sortent pas. La reconstitution du log donne de l'ordre de
`55 mm` réels pour la purge stock. `_KCTRL_PURGE_BALL` complète, valeur par
défaut `120 mm`, posée après `KCTRL_WAIT_FILAMENT` et après le `M109` pour
que rien ne pousse avant que le filament soit dans la tête. `200 mm` donnent
la boule qui se décroche, `180 mm` débordent du bac, `120 mm` est le plafond
retenu. Le rapport
automatique ne mesure rien d'utile — les routines box remettent l'axe
extrudeur à zéro — il le dit désormais au lieu d'afficher un chiffre faux.

Surface imprimable réelle : `X 0 → 300`, `Y 0 → 295`, `Z 0 → 300`. La limite
`Y` est appliquée ligne par ligne pendant l'impression dès qu'un CFS est
déclaré, et met l'impression en pause. Détail et conséquences dans l'ADR-054.

Mise à jour prioritaire : la purge de récupération de `30 mm` n'était pas une
purge stock. Les traces exactes donnent `140 mm` au chargement initial ; le
cycle actif lit maintenant les quantités Orca du G-code, y compris les matrices
de changement de couleur. Trois correctifs distants ont été posés et validés :
quantité de purge, conservation de la route `T1A` pendant l'accès cutter et
suppression de la réconciliation moteur lorsque le propriétaire direct possède
déjà cette route.

L'essai réel suivant est fermé avant retrait : `cut_pos` est resté à `0` à la
position stock `X38 Y304,5` puis jusqu'à la limite machine `Y307,5`. Aucune
rétraction n'a été envoyée. La K1 est revenue chauffes à zéro, axes libérés,
`T1A` chargé, deux capteurs filament actifs, mesh `11 × 11` et Z `−0,04 mm`.
Tout nouvel essai cutter est interdit avant une vérification mécanique à froid
du levier et de son capteur. Voir ADR-040.

Mise à jour prioritaire : la gate physique directe T1A est close KO avant tout
effet filament. Le préflight actif a refusé `auto_refill=1` après restart ; le
rollback a restauré le propriétaire désactivé, les chauffes zéro, les axes
libérés, le `11 × 11` et le Z `−0,04`. Aucune chauffe, trame CFS, coupe, purge,
avance ou rétraction n'a eu lieu ; le filament reste engagé selon les deux
capteurs. ADR-037 remplace la dérogation sans cutter : retrait = position cutter
puis coupe ; chargement = purge immédiate dans le bac, `3 à 4` allers-retours
de décrochage et preuve caméra. La suite reste hors imprimante.

Thomas a approuvé le 24 août 2026 l'autorité par objectif définie par D-054. Un
Goal actif ou une mission clairement décrite couvre désormais les actions
normalement nécessaires dans son périmètre ; aucun identifiant de gate ni `GO`
exact ne doit lui être redemandé. Les gates restent des preuves techniques
internes. Cette décision couvre la poursuite de la roadmap active, en commençant
par la correction sans action physique de NAVIGATION-V1. Les restrictions explicites
plus récentes et les confirmations de faits physiques restent prioritaires.

La campagne quotidienne `G4-K1-CONTROL-CALIBRATION-UI-CAMPAIGN-V1` est
maintenant réussie et validée sous la capture privée
`20260823-171803-g4-k1-control-calibration-ui-campaign-v1`. Thomas a lancé
depuis l'écran l'unique mesh `6 × 6` Lagrange à `55/140 °C` après `200 s`, puis
a parcouru les huit paliers Z de `5 mm` à `0,1 mm`, confirmé le jeu et enregistré
le Z. L'API termine en phase `accepted`, `mesh_index=1`, qualification
`single_firmware_bounded_mesh`, chemin Z `committed` et Z accepté `−0,04 mm`.

Le profil `k1_p001_t055_r001_n06x06` contient désormais les 36 valeurs du mesh
quotidien réellement mesuré. Le premier contrôle final a signalé un faux KO :
il exigeait encore le hash complet de `printer.cfg` antérieur à la campagne.
Le diff exact entre le backup et l'état final ne change que les six lignes de
points de ce profil. Le validateur vérifie désormais le hash du backup revu,
refuse tout changement hors de ces lignes et compare chaque valeur persistée à
la matrice privée acceptée. Il a obtenu
`CAPTURE_CALIBRATION_UI_LEVEL_OK level=supported` puis
`VALIDATE_CALIBRATION_UI_CAMPAIGN_V1_OK`. La K1 termine `standby`, cibles zéro,
profil transitoire absent, stockage Z `ok`, deux CFS connectés et
`failed_components=[]` / `warnings=[]`.

NAVIGATION-V1 a ensuite été posé sous la capture
`20260824-110936-g4-k1-control-calibration-ui-navigation-v1`. Le préflight, la
pose et la validation SSH indépendante sont verts ; seuls `app.js` et
`.theme/navi.json` ont changé après backup, sans restart ni action physique.
Le vrai navigateur a toutefois obtenu un KO : le bouton apparaît dans Mainsail,
mais `/k1-control/` reste intercepté par le `NavigationRoute` du service worker
et recharge Mainsail. La révision R2 est préparée et 232 tests sont verts. Elle
ne modifie pas `sw.js` : elle ajoute seulement l'alias symbolique original
`access-k1-control -> k1-control` et repointe le bouton vers le préfixe
`/access-k1-control/`, déjà présent dans la denylist exacte du worker. R2 a été
posée et validée sous
`20260824-112535-g4-k1-control-calibration-ui-navigation-v1-r2`. Le vrai Chrome
authentifié confirme le bouton `K1 Control`, son lien exact, le rendu de la page
et le texte « Mesh 6 × 6 et Z enregistrés. La calibration est terminée. »
Aucune nouvelle authentification ni action physique n'a eu lieu.

## Current phase

**P4 — Goals 1 et 2 clos ; meilleur profil observé `11 × 11` actif et
revérifié ; tous les profils actuels ont des défauts de bord ; aucun profil
actuel n'est qualifié robuste ; éditeur point par point disponible hors ligne ;
Goal 3 compte `2/7` exigences passées ; le run thermique R5 est clos KO après
une purge hors bac, sans décrochage de la boule, et une hauteur physique
incohérente ; la caméra locale est maintenant un capteur canonique ; pilote
caméra minimal et R3 validés à froid sans effet ; production volontairement
bloquée**

Le registre local
`packages/k1-control-v1/physical-slices-qualification-v1/` fixe désormais les
sept exigences physiques déjà prévues et la frontière du Goal 4. Son contrôle
retourne `GOAL3_LEDGER_OK_IN_PROGRESS`, avec `2/7` exigences closes. Il interdit
de déclarer le Goal 3 terminé en remplaçant une preuve
humaine par des tests ou en déplaçant une exigence vers un nouveau Goal.

Le pilote historique `G4-K1-CONTROL-CLEAN-AND-REFERENCE-V1` reprend exactement
le carré E4.
Thomas a fixé Geetech et `220 °C`, six allers-retours rapides, puis un frottement
lent piloté par la température réelle avec remontée de `Z32` à `Z34`. Un premier
passage s'est arrêté après chauffe, sans nettoyage, puis les chauffes ont été
coupées. La chauffe séparée est supprimée : le cycle atomique finit autour de
`140 °C` avec les deux cibles à zéro, sans attendre de verdict. Son nouveau
préflight live sans effet est vert à la position sûre `X204,5 Y304,5 Z35`, avec
le `11 × 11` exact et les configurations conformes. Le cycle physique attend
seulement Thomas devant la K1 ; son nettoyage automatique reste clos KO.
ADR-033 réutilise seulement le mouvement E4 qualifié pour décrocher la boule
après une purge explicite dans le bac, sous deux contrôles caméra bloquants.

La caméra `1280 × 720` est accessible en lecture seule sur le service local de
la K1. L'image prise après l'annulation R5 montre le plateau descendu et la tête
garée haute à droite ; elle est rangée dans l'inventaire brut privé. Cette image
ne prouve pas la purge passée. Le document 49 fixe la petite bibliothèque à
apprendre lors de la reprise et interdit de remplacer une image par un marqueur
logiciel.

`G4-K1-CONTROL-GATEWAY-PRIVATE-LAN-NO-AUTH-V1` est installé et validé. Le mot
de passe HTTP Basic n'est plus utilisé sur `4409`. Nginx continue de limiter
l'entrée à la boucle locale et aux plages IPv4 privées ; Moonraker reste lié à
`127.0.0.1:7125` et voit uniquement le proxy local approuvé. L'appel LAN
anonyme de `/server/info` est vert et le vrai Chrome affiche Mainsail en
`Standby` sans erreur. Le fichier de compte persistant reste inutilisé pour un
retour arrière exact. Seul `S57k1_control_gateway` a été rechargé ; aucun effet
physique ni changement de profil mesh n'a eu lieu.

La lecture de passation montrait le profil composite
`k1_p001_t055_r001_n11x11` actif, alors que la capture Goal 2 observait
`default`. La cause de cette dérive intermédiaire reste non qualifiée et la
mission passerelle n'avait envoyé aucune commande de mesh.

L'ancienne nomenclature a conduit à charger le `6 × 6` sous la gate historique
`G4-K1-CONTROL-ROBUST-MESH-ACTIVATION-V1`. ADR-029 corrige cette erreur de
classement : le `6 × 6` est un ancien profil quotidien, pas un profil robuste.
`G4-K1-CONTROL-BEST-CURRENT-MESH-RESTORE-V1` a ensuite remis le meilleur profil
observé `k1_p001_t055_r001_n11x11` actif en une commande. Aucun rollback n'a
été nécessaire. Deux lectures indépendantes ont confirmé sa matrice
`58fd96c5…`, les configurations inchangées, l'état `standby`, les cibles zéro,
les axes libérés, le Z `−0,04 mm` et les deux CFS connectés.

La première tranche physique `G4-K1-CONTROL-CLEAN-MOTION-V1` est close OK.
La capture live strictement en lecture seule
`20260827-clean-motion-v1-read-only-sources-v3` a qualifié les limites machine
et la zone logicielle stock X `68…94 mm`, Y `304,5…306,5 mm`, trajet X `20 mm`
et delta Z `−0,15 mm`, sans exporter le code complet. Ces valeurs ne prouvent
pas la brosse réelle. Le meilleur profil actuel est actif. Thomas a confirmé le
plateau libre, la brosse visible, la buse observable et l'arrêt immédiat
possible. Le préflight frais était vert. La séquence a référencé XYZ, rechargé
le `11 × 11`, commandé `Z=50 mm` et attendu la fin sans chauffe, extrusion, CFS
ou mesure de mesh. Le premier validateur a comparé à tort la position physique
compensée `50,23 mm` à la consigne ; aucun mouvement n'a été rejoué. La
validation corrigée lit `Z=50,00 mm` côté G-code et confirme la machine au repos,
froide, configurations inchangées et `11 × 11` actif. Le statut est
`CHECKPOINT_C_TECHNICAL_OK_AWAITING_HUMAN_VERDICT`. Thomas a ensuite confirmé
`CHECKPOINT C OK`. Le checkpoint ne sera pas rejoué. D1 a ensuite déplacé une
seule fois la tête à froid jusqu'à
`X81 Y280 Z50`, encore `24,5 mm` avant la zone stock déclarée. L'état final
confirme les chauffes à zéro, aucune route CFS, les configurations inchangées et
le `11 × 11` actif. Thomas a confirmé `D1 OK`. D1 n'a pas été rejoué. D2 a
ensuite approché une seule fois jusqu'à `X81 Y300 Z50`, encore `4,5 mm` avant la
zone stock, à froid et sans autre effet. Thomas a confirmé `D2 OK`, puis D3 a approché une
seule fois jusqu'à `X81 Y303 Z50`, encore `1,5 mm` avant la zone stock, à froid
et sans autre effet. Thomas a confirmé `D3 OK`.

Deux captures longues sous conduite manuelle ont ensuite fixé la grande brosse
autour de `X66..99 / Y303..307 / Z2` et la seconde autour de
`X203..206 / Y303..305 / Z32`, avec sortie sûre à `X203 Y273 Z32`. E2 a validé
le balayage de la grande brosse, E3-R2 l'approche resserrée de la seconde et E4
son carré exact `X203..206 / Y304..305`. Le verdict final humain est `E4 OK`.
Les chauffes sont à zéro, aucune route CFS n'est engagée, les configurations
sont inchangées et le `11 × 11` reste actif. La prochaine exigence est le
nettoyage réel borné suivi d'une unique référence Z avec buse propre.

La recette de mesure quotidienne qualifiée reste `6 × 6` Lagrange avec un seul
mesh standard ; cela ne signifie pas que son profil résultant est robuste ni
meilleur aux bords. L'autonomie de calibration quotidienne standard est maintenant
atteinte : la campagne a réussi sans console et le vrai écran corrigé ouvre
depuis Mainsail sans nouvelle authentification ni traduction Codex. Le mode
précision composite est techniquement qualifié, mais sa comparaison physique
a refusé la promotion : il reste caché jusqu'à qualification d'un profil dérivé
qui corrige les bords.

La comparaison V2 a maintenant fourni ce verdict. Avec le Z temporaire
`−0,24 mm` observé pendant l'impression, le composite améliore nettement la
grande zone centrale, mais plusieurs bandes de bord sont beaucoup plus
mauvaises. Il n'est donc pas promu dans l'interface. Le calcul exécuté avec le
`bed_mesh.py` exact borne l'écart bicubique/direct à `0,009877883 mm` ;
l'interpolation n'explique pas seule les défauts. Le profil physique
`k1_p001_t055_r001_n11x11` reste une source immuable et le robuste reste le
repli. L'état distant final après la fin de l'impression n'a pas été
re-préflighté pendant cet audit.

`MESH-EDITOR-OFFLINE-V1` est maintenant close sans action imprimante. Le
paquet local crée `k1_p001_t055_r001_n11x11_tuned_v001`, conserve séparément
source, demande, correction normalisée et matrice finale, puis exporte un
document canonique ou un bloc Klipper déterministe. La normalisation utilise
la surface bicubique exacte `31 × 31` et remet sa moyenne à zéro. La grille
orientée de 121 cellules, l'historique, les gardes, l'aperçu 3D et la fausse API
ont été validés dans le vrai navigateur. Aucun transport K1 n'existe dans ce
paquet.

La mission active reste `MESH-EDGE-DIAGNOSTIC-V1`, mais son premier motif source
est invalide : la tête a bougé et chauffé sans déposer de filament. Le G-code
minimal n'avait ni résolution d'outil CFS, ni chargement, ni purge. La mention
`T0` venait de Codex et n'est pas un fait fourni par Thomas. Ce passage ne prouve
ni une buse bouchée ni le comportement du mesh.

La capture `20260826-090956-mesh-edge-diagnostic-v1` a maintenant obtenu le
rollback exact et `VALIDATE_MESH_EDGE_DIAGNOSTIC_V1_OK`. Le profil diagnostic
et les quatre G-code sont absents, la base `printer.cfg` exacte est restaurée,
le robuste est actif, les cibles sont à zéro, les axes sont libérés, le runtime
Z est sûr et les deux CFS sont connectés. Aucun nouveau motif ne part avant une
route filament résolue et une purge visible fraîche.

`CFS-READ-ONLY-AUDIT-V1` est ensuite clos OK sous la capture privée
`20260826-final-cfs-read-only-audit-v1`. Les empreintes des cinq fichiers
surveillés sont identiques avant et après la collecte. La K1 est restée
`standby`, cibles zéro, axes libérés, robuste actif, Z `−0,04 mm`, stockage
`ok`, mouvements bas désarmés et deux CFS connectés. Aucun G-code, chauffage,
mouvement, chargement, coupe, purge, restart ou fichier distant n'a été produit.

L'état filament courant est `engaged_unknown` : `filament_sensor` détecte une
présence, mais `box.t_command` est vide et les données persistantes courantes
n'établissent ni outil logique, ni CFS/slot physique actif. L'inventaire des
slots ne prouve pas l'identité du filament engagé. L'historique confirme que le
mapping logique peut être remappé. Aucun débit à la buse n'est prouvé. La
reprise physique reste donc bloquée jusqu'à un nouveau GO, une route résolue et
une purge visible.

Le cycle de production cible est désormais figé par ADR-016,
`docs/25-contrat-cycle-impression-nettoyage-cfs-v1.md` et
`design/job-lifecycle-contract-v1.json`. Orca enverra à terme un unique contrat
`KCTRL_JOB_BEGIN`; K1 Control possédera chauffe, nettoyage, référence Z finale,
mesh/Z, état filament, CFS, purge avec preuve de débit, pause, changement,
runout, reprise et fin. Le bon filament déjà engagé est conservé. Le retrait de
fin devient l'action séparée `Désengager et nettoyer`. Le cœur CFS compilé reste
une frontière à tracer et la bascule Orca avec retrait du `+0,27 mm` reste
fermée et atomique.

La première recette de comparaison V1 est **close KO**. Elle a conservé
l'ancien offset Orca `+0,27 mm` alors que le Z accepté vaut `−0,04 mm`. Le
passage robuste a donc produit une couche trop haute ; le composite n'a pas été
lancé. Les deux fichiers distants ont été supprimés. L'état final conserve le
hash `printer.cfg` exact `f88d6b52…`, le robuste actif, les cibles zéro et les
axes libérés. Toute reprise doit préparer un successeur qui qualifie d'abord le
Z absolu sur un motif court.

L'ADR-013 montre que la limite PRTouch de 36 contacts par séquence ne borne pas
nécessairement la matrice finale : quatre sous-grilles bornées peuvent former
121 mesures physiques `11 × 11` dans la même chauffe et le même référencement.
Le fusionneur hors imprimante est vert. Le composant séparé pour l'unique
sous-grille décalée `5 × 5` a d'abord obtenu le préflight, la pose et deux
validations SSH sous `20260824-113026-g4-k1-control-composite-mesh-subgrid-v1`.
Thomas a ensuite confirmé le plateau libre et `PEI_TEXTURED_A`. La capture
`20260824-113434-g4-k1-control-composite-mesh-subgrid-v1-run` contient exactement
25 contacts et une matrice finie. La qualification a rencontré une course au
restart Klipper, puis le premier delta de reprise a révélé le marqueur persistant
historique `schema: 1` incompatible avec le stockage partagé `version: 1`.
Aucune seconde mesure n'a été lancée. R2 a migré ce seul marqueur atomiquement,
posé les deux composants corrigés et redémarré uniquement Moonraker sous
`20260824-121607-g4-k1-control-composite-mesh-subgrid-recovery-v1-r2`. La reprise
logique a qualifié la matrice existante et la validation indépendante a obtenu
`VALIDATE_RUN_COMPOSITE_SUBGRID_V1_OK`. État final : `standby`, cibles zéro,
axes non référencés, profil robuste actif, Z `−0,04 mm`, stockage `ok` et deux
CFS connectés.

La première recette complète a prouvé qu'une grille rectangulaire `5 × 6`
déclenche elle aussi un `IndexError` propriétaire, après ses 30 contacts. Le
rollback était vert. R2 a remplacé les rectangles par quatre carrés `6 × 6`
recouvrant la ligne et la colonne centrales. La capture
`20260824-131000-g4-k1-control-composite-mesh-v1-r2-run` a obtenu `144/144`
contacts et 121 positions uniques. La fusion initiale a refusé un écart brut
maximal `0,147858 mm` avant toute persistance ; le rollback a de nouveau laissé
la K1 sûre.

Les journaux exacts montrent un biais constant nord/sud ajouté par le
post-traitement local PRTouch. Le delta de reprise posé sous
`20260824-155319-g4-k1-control-composite-mesh-recovery-v1` conserve l'état exact
et aligne un seul biais constant par carré, à moyenne pondérée nulle. L'écart
résiduel maximal vaut `0,043745029 mm` et la moyenne `0,013871331 mm`. La reprise
sans chauffe ni mouvement a persisté `k1_p001_t055_r001_n11x11`, relu sa matrice
exacte, puis rechargé le profil robuste. La validation indépendante a obtenu
`VALIDATE_RUN_COMPOSITE_MESH_V1_OK`. État final : `standby`, cibles zéro, axes
non référencés, profil robuste actif, profils `6 × 6` et `11 × 11` persistants,
Z `−0,04 mm`, stockage `ok` et deux CFS connectés. Voir
`docs/21-g4-k1-control-composite-mesh-v1.md`.

The repository baseline, stock acquisition, complete Orca/G-code intake and
passive P1–P5/PETG trace are complete. Gate G3 is passed for offline design and
simulation only. No further printer mutation is authorised after the completed
gate. The deployed printer-side slices are `G4-SSH-KEY`, the V3 + PATHS-V1
control foundation, the Z/mesh runtime carrying one accepted Z record, the
calibration path and the robust mesh from FIRST-CALIBRATION-V2. Production and
every new physical calibration action remain closed.

Thomas rejected `G4-ZSAFE-START-V1` before deployment. Its fixed `+0.27 mm`,
single `default` mesh and manual clean flow are not a production solution. The
remaining files are historical, marked `rejected_never_deploy`, and fail closed
if loaded accidentally.

The active target is `K1-CONTROL-V1`: one coherent, parameterised product with
a simple daily interface, a Mainsail expert view candidate, persistent accepted
Z calibration, meshes by plate/temperature, safe configurable start/clean/purge,
dynamic two-CFS temperature ownership and one versioned Orca contract. It is
being prepared by reversible slices. The complete offline prototype is now
green. V1 was authorised but stopped before mutation because the required
`logrotate` was absent. V2 reused the bounded stock syslog and reached a working
Mainsail through an SSH tunnel, then was rolled back because Mainsail `v2.18.2`
cannot satisfy the required Moonraker-account gate. V3 moves authentication to
nginx and changes no print behaviour. Les GO V3 exacts renouvelés ont permis de
corriger, avec rollback complet entre les KO, le transport stdin, les droits du
fichier et du dossier parent, puis la transition nginx de la boucle locale vers
le LAN. La capture finale `20260821-015722-g4-control-foundation-v3` est verte :
Moonraker reste sur `127.0.0.1:7125`, Mainsail authentifié écoute sur
`0.0.0.0:4409`, le compte a été vérifié par Thomas, les services Creality sont
intacts, Klipper est `standby`, les chauffes sont à zéro et les deux CFS `1.1.3`
sont connectés. Après ouverture du vrai tableau de bord, deux avertissements ont
prouvé que les racines `config` et `gcodes` dérivées du data path Moonraker sont
distinctes des chemins Creality actifs. La connexion fonctionne, mais
l'intégration du gestionnaire de fichiers reste incomplète. Une inspection
distante bornée et sans mutation a confirmé les deux dossiers Moonraker vides.
Le candidat séparé `G4-K1-CONTROL-FOUNDATION-V3-PATHS-V1` a reçu son GO exact
renouvelé après revue et a été déployé sous la capture
`20260821-111001-g4-control-foundation-v3-paths-v1`. Les deux racines Moonraker
pointent maintenant vers les chemins Creality actifs, `config` est en lecture
seule via l'API et `gcodes` reste en lecture/écriture. Une validation indépendante
a confirmé l'absence d'avertissement, toute la pile verte et aucun changement du
comportement d'impression. L'acceptation durable et ses huit heures d'observation
commencent sur cet état final retenu.

## Confirmed facts

- Passive session `20260820-154056-p123` captured P1, P2, P3, P4, two P5
  attempts and one P1 PETG run. All jobs finished; the trace ended with nozzle
  and bed targets at zero.
- P4 proved that the `+0.27 mm` post-processor correction appears only after
  `START_PRINT`; startup purge and other earlier low operations remain
  unprotected.
- Live Z changes invoke `Z_OFFSET_APPLY_PROBE`, but the end-of-print path applies
  the exact inverse and prepares `0.000` for persistence. The current workflow
  therefore erases the correction it appeared to save.
- P1 PETG required a final visible correction of `+0.38 mm`, `+0.11 mm` above
  the file baseline, after briefly reaching `+0.40 mm`.
- P2 and P3 have the same 639 recorded settings and showed no reported physical
  difference despite separate versus assembled objects. One `+0.010 mm` live Z
  click occurred during P3, so the pair is not entirely untouched; it provides
  no evidence that object count alone explains the historical shifts.
- The second corrected P5 completed without a pause and followed nozzle targets
  `115 -> 220 -> 205 -> 220 -> 0 °C`. The first `220 °C` confirms the startup
  override; the second equals the requested target and cannot prove ownership.
- Every file still receives stock PA `0.044` during startup before its own PA
  becomes active roughly three minutes later.

- The accepted design route is a strengthened stock stack before BTT Eddy or a
  full firmware replacement. It now means one coherent control product, not a
  fixed Z patch followed by unrelated settings. This authorises offline design,
  not deployment.
- The accepted Z rule is explicit: live changes belong to a calibration session;
  only `Enregistrer` creates the persistent record. It survives print end and
  reboot, but a new reference calibration invalidates it.
- Moonraker MIPS is pinned to embedded commit
  `fccffa96c63ed77dc3953e18615e9fe9cd3d69ea`; Mainsail is pinned to `v2.18.2`.
  Their archives, security policy and paths are fixed, but memory and
  coexistence with the screen and two CFS still require the named G4.
- A bounded read-only capacity snapshot found about 209 MiB total RAM, 118 MiB
  available, Python 3.8.2, 4.2 GiB free on `/usr/data`, no Moonraker process and
  no listener on its usual port. No remote mutation occurred.
- A private, Git-ignored intake exists under
  `inventory/raw/user-inputs/20260820-full-system-audit/` for Orca exports,
  existing projects, G-codes, custom scripts, photos and recovery artefacts.
- The first private Orca and test-suite intake is complete: 24 baseline files
  and 13 test-suite files were copied locally and verified by SHA-256 without
  changing their sources. Raw files and manifests remain ignored by Git.
- Six candidate G-codes are now available offline. P2 and P3 have the same 639
  recorded settings, duration, material estimate and two-layer geometry, while
  differing as five separate objects versus one assembled object. They form the
  cleanest current object-structure comparison.
- Ironing is enabled on P1, P2 and P3. Because it is shared and occurs at the
  top surface, it does not invalidate their first-layer comparison; top-surface
  defects must nevertheless remain separate from Z observations.
- The supplied `P5-CFS-ONE-CHANGE` is not a one-change file: it contains eleven
  tool commands and ten automatic changes between PLA targets of 205 and 220
  degrees. It is deferred until a replacement G-code proves exactly one change.
- Every supplied G-code still inserts the temporary `+0.27 mm` correction after
  `START_PRINT`, so none protects a purge or low move executed inside that
  stock macro.
- BTT Eddy is not currently mandatory. Its closest K1 Max `2.3.5.34` + CFS
  integration documents beta Z-offset behaviour, repeated recalibration and
  build-plate risk; it remains a measured fallback if deterministic PR Touch
  still fails.
- Codex has standing authority to manage the complete Git and GitHub lifecycle of this repository, including pull-request fusion into `main`, without another `GO`; printer mutations remain controlled separately by G4.
- Passwordless root SSH is active through the local alias `k1max-root`. The alias selects one dedicated ECDSA P-256 key, refuses password fallback and passed two independent final connections.
- The machine runs Dropbear `2019.78`; Ed25519 public-key authentication is unavailable in this version, so the working key is ECDSA P-256.
- Passive session `20260819-215124-long` completed automatically after a normal long production print returned to standby. Codex performed no printer-side mutation.
- The stock startup applied pressure advance `0.044`; the print file then restored `0.03` at the first layer. The active value remained `0.03` through the automatic CFS refill and to the end.
- The CFS detected runout, selected another slot it classified as equivalent PLA and resumed automatically in about 2 minutes 54 seconds.
- At startup, the CFS reported that it could not read the purge-speed data and then used its fixed `220 °C` purge temperature despite first-layer and normal print targets of `190 °C` and `195 °C`; the compiled implementation prevents proving the exact causal link between those two events.
- During that equivalent-material refill, the temperature sequence was `195 -> 140 -> 220 -> 195 -> 220 °C`. The resumed print stayed at `220 °C` until Thomas manually restored `190 °C` at `23:04`.
- Visible Z homing origin remained `+0.27 mm` for the whole session; no live Z correction was reported.
- After completion and return to standby, the stock runtime briefly requested `150 °C` before returning the nozzle target to zero.
- Thomas judged the finished part broadly correct, with rough/granular ironing areas provisionally attributed to OrcaSlicer settings rather than the observed CFS temperature ownership.

- Target machine: older-generation Creality K1 Max.
- Printer firmware: `2.3.5.34`, Buildroot 2020.02.1, Linux 4.4.94 on MIPS.
- The manufacturing identity partition reports board `CR4CU220812S12`, structure version `0`.
- The startup selector therefore loads the S12 structure-0 stock configuration; the active header and version match it.
- `/etc/ota_info` still reports `CR4CU220812S11`; this is now classified as inconsistent OTA metadata, not the active configuration identity.
- Classic K1 CFS upgrade installed.
- Two CFS units are in use.
- Both CFS units show firmware `1.1.3` on the printer UI; no machine version file has yet confirmed it.
- Active configuration entry point: `/usr/data/printer_data/config/printer.cfg`.
- `printer.cfg` includes `sensorless.cfg`, `gcode_macro.cfg`, `printer_params.cfg` and `box.cfg`.
- `START_PRINT` invokes the CFS, homing, nozzle-cleaning and levelling chains after slicer input.
- `box.cfg` sets `Tn_extrude_temp` to `220`.
- The CFS `BOX_*` implementation is delivered as a compiled `box_wrapper` module; only its small Python loader is readable.
- `CXSAVE_CONFIG`, the principal `CX_*` startup helpers, `G28` and the PR Touch probing path have been captured and mapped from readable Python sources.
- `G28` invokes the PR Touch Z routine, which uses five measurements, selects the median and applies `self_z_offset` when establishing the Z origin.
- The active saved Z offset is `0.000`; one historical snapshot contains `-0.025` before later snapshots return to zero.
- `/usr/data` is persistent ext4 storage; Klipper logs currently account for about 1.6 GiB.
- OrcaSlicer is the usual slicer; Creality Print remains available.
- The Z-offset or Z-reference problem existed before the yellow bed springs were installed.
- The springs improved bed levelling but changed nothing about the Z problem.
- CFS filament changes can override intended nozzle temperatures.
- Startup and calibration sequences can be excessively long and opaque.
- Earlier G-code post-processing successfully removed a redundant tool command and applied a temporary ironing offset, proving that some slicer-side workarounds are useful but insufficient against later firmware macro overrides.
- Session `20260819-185157-g3-aba` completed A1, B and A2 without reboot and without a fourth print.
- B and A2 each exposed multiple Z-establishing phases around nozzle cleaning; A2 reached retry index 7 and contained large internal outliers before converging near the `0.21–0.26` group.
- The stock runtime injected pressure advance `0.044` during B and A2 even though both private G-codes request `0.03` after `START_PRINT`; the final active value was not observable in this capture.
- Thomas changed bed-screw tension between the trials and again around A2. This may have improved the layer but makes the geometry comparison non-qualified.
- A1, B and A2 all completed with broadly usable physical results after manual tuning.

## Reported but not yet verified from the machine

- Exact CFS firmware source and per-unit hardware revision.
- Physical board marking; software selection is S12 structure 0, but physical confirmation remains desirable before firmware recovery.
- Exact Klipper commit/version.
- Recovery image compatibility with this exact machine revision.
- Whether a long print followed by a differently configured or multi-object file triggers the large historical Z shift reported by Thomas.

## Completed

- `G4-ZSAFE-START-V1`, ADR-003 and their former gate are explicitly rejected;
  the historical macro now fails closed if loaded by mistake.
- The durable product need and target behaviour are recorded in
  `docs/10-systeme-pilotage-perenne.md` and ADR-004.
- Mainsail, Moonraker, Creality K1 Series Annex, Creality Helper Script, its CFS
  fork, KAMP and the available calibration approaches were compared against the
  exact captured stack in `docs/11-compatibilite-interfaces-et-calibration.md`.
- A machine-readable `K1-CONTROL-V1` contract now forbids a universal fixed Z,
  requires explicit persistence/invalidation, keys meshes by plate/temperature,
  fixes dynamic temperature ownership and guards every production hazard.
- Offline contract tests were added before any printer-side implementation.
- A dependency-free `K1 Control` web prototype and pure Python Z/mesh/temperature
  state engine now run only on synthetic data under `prototype/`.
- Desktop and narrow-screen browser checks passed. Live adjustment, explicit
  commit, simulated restart persistence and reference-calibration invalidation
  behaved as intended with no JavaScript error.
- The screen now talks to a loopback-only fake Moonraker that applies the Python
  state rules instead of changing browser state directly.
- The executable offline matrix passes all 17 required Z, mesh, sequence,
  temperature, two-CFS, Orca and rollback scenarios.
- The full Orca start/end/tool-change contract and expanded fixtures are ready;
  the active Orca profile and legacy `+0.27 mm` post-processor are unchanged.
- A local bundle containing the three pinned Moonraker/nginx/Mainsail archives
  was built and verified. Binary payloads remain temporary and outside Git.
- V1 had exact paths, first-login tunnel, backup, checksums, no-motion
  validation, resource gates and rollback, but its missing target dependency
  invalidated the package before deployment. V2 preserves these controls.
- The real V1 preflight confirmed standby, zero heater targets, S12 structure
  0, firmware `2.3.5.34`, about 117 MiB available RAM, 340 KiB swap in use,
  stock ports, T1/T2 connected on `1.1.3`, and all V1 targets absent.
- The same preflight proved that neither `logrotate` nor `/etc/logrotate.d`
  exists. V1 performed no mutation and is closed.
- V2 uses the existing `/sbin/syslogd -n` through `/dev/log`; BusyBox reports
  its default 200 KiB limit and one rotated backup. No logging dependency is
  installed.
- The exact V2 GO was received. Real attempts exposed Buildroot transport,
  nginx path, permission, Moonraker provider, service-stop and WebSocket-origin
  gaps. The corrected stack loaded the real Mainsail dashboard through a tunnel.
- Mainsail `v2.18.2` has no Moonraker account workflow. V2 could not remove
  loopback trust and still keep Mainsail working, so every attempt was rolled
  back and V2 is closed.
- Final post-rollback checks found `/usr/data/k1-control-v1` and both project
  services absent, ports `7125`/`4409` closed, stock ports `80`/`8080`/`9999`
  listening and all named Creality processes present.
- Thomas selected nginx authentication. Offline inspection proved the pinned
  MIPS binary contains `auth_basic` and `auth_basic_user_file`. V3 uses a
  masked local prompt, one salted SSHA record, HTTP `401/200` checks, private
  IPv4 source limits and strips credentials before proxying to Moonraker.
- Les GO V3 exacts ont autorisé les reprises après rollback. Les écarts stdin,
  droits du fichier, traversée du dossier parent et transition nginx vers le
  LAN ont été corrigés avec tests de non-régression.
- La capture finale `20260821-015722-g4-control-foundation-v3` a installé la
  fondation, créé et vérifié le compte, ouvert le LAN et obtenu `VALIDATE_OK`.
  Moonraker reste en boucle locale, Mainsail authentifié écoute sur `4409`, les
  ports Creality sont présents et le vrai tableau de bord est fonctionnel.
- Après pose, environ 103 Mio de RAM restent disponibles et la croissance swap
  mesurée est de 36 Kio. Klipper est `standby`, les chauffes sont à zéro, les
  axes ne sont pas homés et les deux CFS `1.1.3` sont connectés.
- La capture `20260821-111001-g4-control-foundation-v3-paths-v1` a aligné les
  racines Moonraker sur les chemins Creality par deux liens, rendu `config`
  accessible seulement en lecture via l'API, conservé `gcodes=rw` et obtenu
  `VALIDATE_PATHS_V1_OK` sans transmettre de G-code. Les avertissements ont
  disparu et seule l'instance Moonraker dédiée a été redémarrée.
- L'observation finale a couvert l'impression normale lancée manuellement à
  12:48. Thomas a confirmé qualité correcte, un seul PLA et aucune intervention.
  Le trou du premier observateur local, de 15:07 à 18:43, a été couvert
  séparément par le journal Klipper persistant : aucun arrêt Klipper/MCU, aucune
  perte de communication, aucune trace Python et aucune erreur interne.
- Le second observateur a atteint sa durée à 20:31:56 et fermé avec `exit_code=0`.
  La validation finale en lecture seule a obtenu `VALIDATE_PATHS_V1_OK` avec les
  axes encore référencés après la calibration manuelle. Le validateur distingue
  désormais correctement une simple vérification de santé d'un préflight de pose.
- Les sources exactes `save_variables.py`, `gcode_macro.py`, `delayed_gcode.py`
  et `bed_mesh.py` ont été copiées en lecture seule dans une capture privée et
  vérifiées par SHA-256.
- Le candidat hors imprimante Z/mesh existe maintenant sous
  `packages/k1-control-v1/z-mesh-runtime-v1/`. Il fournit état Z courant/précédent,
  session provisoire, invalidation, préchauffe, homing guidé, matrices 3–25,
  choix Lagrange/bicubique, commit mesh explicite et garde de mouvements bas.
  Son stockage original utilise validation, SHA-256, `fsync`, remplacement
  atomique et copie précédente. Il ne remplace pas `START_PRINT`, ne contient
  ni CFS, ni extrusion, ni mouvement bas et n'est pas installé.
- Thomas a envoyé le GO exact `G4-K1-CONTROL-Z-MESH-RUNTIME-V1`. Le premier
  préflight a échoué sans mutation parce que deux appels Python avec arguments
  n'indiquaient pas la lecture sur stdin. Le déployeur ajoute maintenant `-`
  avant ces arguments et un test dédié verrouille ce transport.
- Le second préflight en lecture seule est vert sous la capture privée
  `20260821-212431-g4-k1-control-z-mesh-runtime-v1` : `standby`, chauffes à
  zéro, fondation intacte, empreinte initiale conforme, cibles runtime absentes
  et deux CFS `1.1.3` connectés. Aucune copie, sauvegarde distante, inclusion,
  commande Klipper ou relance de service n'a été exécutée.
- Le GO exact renouvelé a ouvert la capture
  `20260821-213732-g4-k1-control-z-mesh-runtime-v1`. Le préflight et le backup
  étaient verts, puis l'état neuf a échoué car `integrity=empty` laissait
  `ready=0`. La garde sans mouvement n'a pas été appelée.
- Le rollback a retiré le runtime mais sa première validation a rencontré T1 en
  reconnexion et une normalisation d'espaces des blocs générés de `printer.cfg`.
  Une complétion bornée a restauré le backup exact sans nouveau restart. Le
  préflight final est vert : runtime absent, hash initial restauré, `standby`,
  axes non homés, chauffes à zéro, T1/T2 `1.1.3` et fondation intacte.
- Le restart a effacé le mesh transitoire `Base`; le profil persistant `default`
  est redevenu actif. Aucun mouvement, chauffe, extrusion, ordre CFS,
  calibration, impression, firmware restart ou reboot n'a été exécuté.
- Le candidat hors imprimante traite maintenant `empty` comme prêt pour une
  calibration mais fermé à la production, attend jusqu'à 60 secondes la
  stabilisation des deux CFS et restaure le backup exact après le restart de
  rollback. Son nouveau hash config est
  `3b0e5215d9bd58a343c57a681668ef1e466465980cceac3b1fd5944fec806f96`.
- Un nouveau GO exact a ouvert la capture
  `20260821-224828-g4-k1-control-z-mesh-runtime-v1`. Préflight et backup étaient
  verts. Après pose, le runtime restait à `ready=0` parce que le parseur exact de
  Creality tronque `K1_CONTROL_LOAD_STATE` en commande `K1` inconnue.
- La source `gcode.py` capturée confirme le découpage
  `([A-Z_]+|[A-Z*/])` : tous les points d'entrée avec un chiffre au milieu sont
  incompatibles. Le candidat emploie désormais `KCTRL_*` pour le runtime, le
  stockage, l'adaptateur et les contrats Orca. Un test rejoue ce parseur exact.
- Le rollback a retiré le runtime, mais un `CXSAVE_CONFIG` Creality tardif a de
  nouveau normalisé seulement les espaces de `bed_mesh default` et `auto_addr`.
  Une complétion bornée a restauré le backup exact sans restart. Le préflight
  final est vert : runtime absent, hash initial, `default`, `standby`, axes non
  homés, chauffes à zéro, deux CFS `1.1.3` et fondation intacte.
- Le rollback offline attend maintenant la reconnexion CFS et une fenêtre
  silencieuse avant sa dernière restauration, puis revérifie l'empreinte après
  trois secondes. Les nouveaux hashes sont
  `1590b918dcdfe70e801c0be40fee4f19ab6b1e2dfa93936975b88aed5d4b1c79`
  pour la configuration et
  `696eabec936bd81300acb4e6882d141c1a9ce2494df3bd1f686ff4ee8cbb8ede`
  pour le module. La suite locale passe `98/98`; la validation en mémoire sur
  le Python/Jinja exact de la K1 obtient
  `K1_EXACT_RUNTIME_OK templates=17 commands=18`.
- Thomas a renouvelé une troisième fois le GO exact. La capture
  `20260822-004338-g4-k1-control-z-mesh-runtime-v1` a confirmé le préflight et
  le backup, puis chargé les objets `KCTRL_*`. `KCTRL_LOAD_STATE` s'est bien
  exécuté, mais la première affectation texte a échoué : le `shlex` Creality
  transforme `VALUE='empty'` en nom nu `empty`, refusé par `ast.literal_eval`.
- Le rollback automatique renforcé a retiré le runtime, attendu les deux CFS et
  la fenêtre silencieuse, restauré le backup exact et revérifié son empreinte.
  Le préflight final confirme runtime absent, `default`, `standby`, axes non
  homés, chauffes à zéro, deux CFS `1.1.3` et fondation intacte. Aucun mouvement,
  homing, chauffe, extrusion, ordre CFS, calibration, impression, firmware
  restart ou reboot n'a eu lieu.
- Les 24 affectations texte utilisent désormais un littéral protégé comme
  `VALUE='"empty"'`. Le déployeur conserve aussi un snapshot avant rollback si
  `ready` reste à zéro. Le hash courant de la configuration est
  `dd7fa02a8b7b9bd46850c90cf2a85afa71ce27cfa263c120ef4e9cca6b48c113` ; celui
  du module reste
  `696eabec936bd81300acb4e6882d141c1a9ce2494df3bd1f686ff4ee8cbb8ede`.
  La suite exécute 99 tests : 98 passent et le contrôle Jinja local ignoré est
  couvert par `K1_EXACT_RUNTIME_OK templates=17 commands=18 string_values=24`
  sur l'environnement exact de la K1.
- Thomas a renouvelé le GO exact pour la capture
  `20260822-011022-g4-k1-control-z-mesh-runtime-v1`. Le préflight frais, le
  backup et la pose sont verts : `DEPLOY_Z_MESH_RUNTIME_V1_OK`.
- La garde `KCTRL_PRODUCTION_ASSERT_ARMED` a refusé l'état vide comme prévu et
  la comparaison avant/après confirme qu'aucune position, origine Z ou cible de
  chauffe n'a changé.
- Un `CXSAVE_CONFIG` différé a ensuite normalisé uniquement l'indentation des
  blocs générés `bed_mesh default` et `auto_addr`. Le diff complet ne contient
  aucun changement de valeur, section ou inclusion, et la comparaison
  normalisée obtient `PRINTER_CFG_NORMALIZED_EQUIVALENCE_OK`.
- Le validateur épingle l'empreinte immédiatement posée et l'unique empreinte
  normalisée observée, tout en exigeant toujours une inclusion et les hashes
  exacts des deux fichiers runtime. La validation indépendante obtient
  `VALIDATE_Z_MESH_RUNTIME_V1_OK`.
- État final retenu : `standby`, axes non homés, chauffes à zéro, `default`,
  deux CFS `1.1.3`, fondation intacte, `ready=1`, `integrity=empty`,
  `accepted_z_valid=0`, `block_reason=no_accepted_z` et `low_moves_armed=0`.
  Le runtime est installé mais ne peut pas encore armer un travail de production.
- La suite courante exécute 131 tests : 129 passent et deux contrôles Jinja
  locaux sont ignorés. Le runtime installé a déjà passé son contrôle exact sur
  la K1 ; l'overlay a également passé son parse exact en mémoire avant sa pose.
- `G4-K1-CONTROL-CALIBRATION-PATH-V1` est installé et validé sous la capture
  `20260822-124207-g4-k1-control-calibration-path-v1` : un fichier, un include,
  un `RESTART` hôte et une validation sans mouvement.
- Le candidat `G4-K1-CONTROL-FIRST-CALIBRATION-V1` est préparé hors imprimante.
  Son contrat fixe `PEI_TEXTURED_A`, `55/140 °C`, `200 s`, nettoyage stock
  borné à `180 °C`, deux meshes `6 × 6` Lagrange et un seuil point par point de
  `0,025 mm`, sans rerun automatique.
- Thomas a validé ces paramètres hors imprimante. Son `GO` générique ne nomme
  pas la gate exacte et précède le commit révisé ; aucune autorisation distante
  n'est donc consommée.
- Le pilote local découpe préparation, chaque mesh, qualification, persistance,
  chaque palier Z, acceptation, annulation et rollback. Son mode par défaut
  `Plan` ne contacte pas la K1. Aucune action distante n'avait été exécutée
  avant le GO exact décrit ci-dessous.
- Thomas a ensuite envoyé le GO exact. La capture
  `20260822-140602-g4-k1-control-first-calibration-v1` a passé le préflight,
  créé et vérifié le backup, préparé la machine puis mesuré exactement deux
  meshes. La qualification est KO : maximum `0,062125 mm`, moyenne
  `0,018049 mm`, seuil `0,025 mm` sur 36 points.
- Le pilote a coupé les chauffes et s'est arrêté sans rerun. Aucun profil cible
  n'a été persisté, aucun stockage Z n'a été créé et aucune session Z n'a été
  ouverte. Le contrôle final en lecture seule a confirmé `printer.cfg` exact,
  profil cible absent, état Z absent, `standby` et cibles de chauffe à zéro ;
  les axes restent référencés après les mesures.

- Complete-system audit, A/B/C comparison, safety invariant, input contract and
  time-bounded roadmap documented in
  `docs/08-audit-systeme-complet-et-trajectoire.md`.
- ADR-002 proposes an analyser-first strengthened stock route and defines the
  later BTT Eddy decision gate.
- Private intake folders and exact deposition instructions created and verified
  as ignored by Git.
- Public repository created.
- Scope, strategy and safety boundary documented.
- Agent rules, gates, roadmap and acquisition protocol prepared.
- Public/private data separation defined.
- Notion project branch created separately as the long-form personal register.
- Gate G1 passed and target identity confirmed.
- Read-only acquisition `20260819-1627-k1max-stock` completed.
- Raw material retained under ignored local storage.
- Redacted manifest, service map, mount map, checksums, include graph, macro index and findings produced.
- Gate G2 passed with explicit limitations.
- Follow-up read-only acquisition `20260819-1726-k1max-targeted-sources` completed.
- S11/S12 runtime configuration identity resolved as S12 structure 0.
- Readable CX, persistence, homing and PR Touch sources mapped; compiled CFS boundary recorded.
- Comparable A1/B/A2 trace protocol completed with fixed conditions, Q1–Q5 qualification and a custom-installation decision matrix.
- Private session, event timeline and comparison templates added under `experiments/g3/`.
- Bounded execution prompt prepared and used; all physical actions were performed by Thomas.
- Private G3 files A/B compared locally: 637 slicer settings and all 34 non-motion control commands are identical.
- Both files apply Z protection `+0.27 mm` and pressure advance `0.03` after `START_PRINT`; B changes only the Y dimension from `200` to `201 mm` and the resulting movements.
- The stock bed check selects four near-corner points randomly, measures each three times and can regenerate and save the mesh when at least two corners exceed its tolerance.
- A1/B/A2 is now the selected first physical sequence; reboot and multi-filament CFS tests are deferred.
- A1/B/A2 session report and cleaned event summary produced. Q1 passed, Q2–Q4 did not pass and Q5 is inconclusive.
- `G4-SSH-KEY` prepared, approved, deployed and validated without any service restart.
- Final `/root/.ssh/authorized_keys` state: one active ECDSA key, root ownership, mode `600`, final recorded SHA-256 `eae61f0314dbcdfaa9a02a42352592e3b175a5d35a0d501cb909b365697eb6af`.
- Local SSH configuration was backed up before adding the tested `k1max-root` alias.
- Read-only production observer added and validated with a six-second subscription probe: one persistent Klipper connection, three state samples, no repeated query traffic and no socket-close errors inside the capture.
- Long production capture `20260819-215124-long` completed with 6,748 state records and an automatic observer shutdown after standby.
- Cleaned findings, event summary and sanitisation report produced for the long capture; raw evidence remains local and ignored.
- Final pressure advance ownership measured: startup `0.044`, then file-requested `0.03` active through the CFS refill and print end.
- Equivalent-PLA CFS refill temperature override measured and confirmed: stock resume returned to `220 °C` instead of preserving the prior print temperature.
- Exact live copies of `printer.cfg`, `gcode_macro.cfg` and `box.cfg` were
  retrieved read-only and matched their recorded SHA-256 hashes.
- The production G-code contains no `M104`/`M109` request for `220 °C`; the CFS
  module and its generic PLA database own that value.
- The static `G4-CFS-TEMP-PLA` candidate was rejected by Thomas before
  deployment because it hard-coded Geeetech PLA and `190/195 °C`.
- Its deployable patch, helper, OrcaSlicer contract, deployment procedure and
  dedicated test were removed from `main`; the rejected ADR remains as history.
- The accepted requirement is dynamic: G-code or Thomas owns every explicit
  phase temperature, equivalent refill preserves the active target, and a true
  material change distinguishes old-material unload, declared transition purge
  and next-tool print targets. The CFS never chooses a hidden fallback.

## Next safe action

Au début de la prochaine session, annoncer explicitement à Thomas :

- autonomie calibration quotidienne standard : **atteinte** ;
- autonomie de création et d'édition **hors ligne** d'un profil dérivé :
  **atteinte** ;
- autonomie du mode Précision réellement installé : **non atteinte** ;
- autonomie production : **non atteinte** ;
- la sous-grille composite `5 × 5` est qualifiée avec 25 contacts ;
- le profil physique `11 × 11` reste une source immuable ; l'éditeur local
  v001 est validé, mais son exposition utilisateur reste fermée jusqu'à la
  qualification physique d'un profil dérivé ;
- l'autonomie production reste non atteinte.

Le rollback de la tentative invalide est clos sous la capture
`20260826-090956-mesh-edge-diagnostic-v1`. La restauration exacte, le retrait
du profil diagnostic et des quatre G-code, le retour au robuste, les cibles
zéro, les axes libérés et la validation finale sont verts. Aucun motif n'a été
relancé.

La reprise ultérieure doit repasser hors imprimante, ne supposer aucun `T0`,
résoudre l'outil logique vers le CFS/slot réel et exiger une purge visiblement
réussie avant chaque variante. La gate doit ensuite seulement prouver le sens
d'une petite correction de `0,010 mm`, sa répétabilité aux bords et l'influence
du PTFE sans dégrader le centre. Le mode Précision reste caché.

Le chemin borné `G4-K1-CONTROL-CALIBRATION-PATH-V1` ajoute ce qui manquait pour
évaluer le premier Z sans console libre ni valeur cachée. Son premier préflight
réel a échoué avant écriture sur une ligne SSH
trop longue. Le transport Jinja corrigé par stdin a ensuite obtenu
`PREFLIGHT_CALIBRATION_PATH_V1_OK` sous la capture `20260822-113503`. La pose
autorisée sous la capture `20260822-115608` a ensuite posé l'overlay, mais sa
validation a interrogé le socket Klipper pendant le `RESTART`. Le rollback
repris sur le backup exact a obtenu `ROLLBACK_CALIBRATION_PATH_V1_OK`, puis le
préflight final a prouvé la base exacte, l'overlay absent et la pleine santé.
Aucune chauffe, homing, mouvement, mesure mesh ou écriture Z n'a eu lieu.

Le déployeur attend maintenant le socket de façon bornée après pose et avant le
`RESTART` du rollback. Le GO renouvelé a ensuite retenu la pose sous la capture
`20260822-124207-g4-k1-control-calibration-path-v1` avec
`DEPLOY_CALIBRATION_PATH_V1_OK` et `VALIDATE_CALIBRATION_PATH_V1_OK`. L'overlay
et son unique include sont installés avec leurs empreintes exactes ; le runtime
reste vide, les axes sont non référencés, les chauffes à zéro et la garde à vide
refuse sans changement physique.

`G4-K1-CONTROL-FIRST-CALIBRATION-V1` a consommé son GO exact sous la capture
`20260822-140602-g4-k1-control-first-calibration-v1`. Les deux meshes ont été
mesurés, mais leur écart maximal `0,062125 mm` dépasse le seuil `0,025 mm`.
L'arrêt KO a laissé la base persistante exacte, sans profil cible et sans état Z.
L'analyse hors imprimante a produit `FIRST-CALIBRATION-V2` : six meshes, deux
médianes indépendantes de trois, qualification moyenne/RMS/maximum et aucun
septième passage. Thomas a donné le GO exact. La capture
`20260822-160948-g4-k1-control-first-calibration-v2` a exécuté les six mesures
et accepté leur répétabilité : moyenne absolue `0,010788694 mm`, RMS
`0,013996452 mm`, maximum `0,034352 mm`. Le profil robuste
`k1_p001_t055_r001_n06x06` est conservé.

L'endpoint `update_mesh` a réellement conservé le homing au lieu de redémarrer,
ce qui a déclenché un faux KO du validateur. Le diff exact ne contenait que la
matrice robuste transitoire. Une reprise bornée a vérifié backup, hashes,
runtime vide et matrice, puis exécuté le commit déjà revu. Le pilote et son test
attendent maintenant ce comportement réel.

Le chemin Z a été repris avec Thomas présent sans refaire les six meshes. Une
pile de dix épaisseurs a évalué la cale à `0,09 mm`. La friction est devenue
nette à `−0,05 mm`; le cran retenu `−0,04 mm` laisse cette cale libre et vise le
jeu final `0,10 mm`. Thomas a confirmé le constat. Le Z a été parqué, persisté
atomiquement et validé. État final observé : `standby`, cibles zéro, profil
robuste présent, stockage `ok`, `accepted_z_valid=1`,
`accepted_z_offset=-0,04`, `session_active=0`, chemin `committed` non armé.

Le premier contrôle final a été un faux KO local : Klipper génère l'en-tête
persistant `#*# [bed_mesh ...]`. Le pilote cherchait sa forme non commentée. Le
contrôle et son test ont été corrigés sans mutation imprimante ; la relance en
lecture seule a obtenu `VALIDATE_FIRST_CALIBRATION_V2_OK`.

À ce stade historique, `CALIBRATION-UI-V1` était préparé hors imprimante. Il fournit un
contrôleur Moonraker serveur et une page réelle avec choix de plaque,
températures, stabilisation, matrice, interpolation, enregistrement, annulation
et restaurations. Sa pose ne devait lancer aucune calibration et devait
redémarrer Moonraker seulement. Il n'était pas encore installé ni validé sur la
machine ; l'autonomie calibration n'était donc pas encore atteinte à cette
étape. La campagne écran close depuis a levé ce blocage pour le mode quotidien
standard.

La revue post-calibration a rendu le candidat compatible avec l'état final réel :
les phases fermées admises sont `idle`, `committed` et `cancelled`; les lectures
Moonraker utilisent le `curl` Creality sans `-fsS` et `+` pour les espaces. Le
préflight compile et importe les sources en mémoire avec le Python Moonraker
`3.8.2` exact, par stdin, et vérifie aussi l'empreinte du déployeur. Le plan local
et le préflight réel en lecture seule sont verts. Aucun fichier distant ou
restart n'a été produit. La pose attend toujours le GO exact UI séparé.

Thomas a ensuite autorisé cette gate. La capture
`20260822-192821-g4-k1-control-calibration-ui-v1` a obtenu le préflight et le
backup exact, puis le premier transfert a échoué avant toute pose parce que
l'OpenSSH Windows a tenté SFTP sur un Dropbear sans `sftp-server`. Le rollback
automatique a restauré la base exacte, retiré les chemins candidats et
redémarré seulement Moonraker. Le préflight final est vert et le staging est
vide. Le transport corrigé utilise `scp -O` et le rollback retire désormais le
staging exact. Ce changement de déployeur exige un nouveau GO exact avant une
seconde tentative. Le paquet corrigé a déjà repassé
`PREFLIGHT_CALIBRATION_UI_V1_OK` en lecture seule.

Thomas a renouvelé le GO exact. La capture
`20260822-202014-g4-k1-control-calibration-ui-v1` a posé le paquet et passé les
contrôles par fichiers/API, mais la recette dans le vrai navigateur a révélé
que le service worker Mainsail masquait `/k1-control/` sur l'origine
`127.0.0.1:4409` et que le dossier UI créé en `0700` était interdit à nginx.
Le journal nginx a confirmé `Permission denied`. Le rollback exact a retiré
l'UI et le composant, restauré la configuration puis obtenu un préflight final
vert. Aucun chauffage, homing, mouvement, mesh ou Z n'a été exécuté.

Le candidat impose et vérifie désormais le mode `0755` du dossier UI. Le
lanceur calibration utilise l'origine isolée
`http://localhost:4409/k1-control/` sur le même tunnel afin d'éviter le service
worker Mainsail. Thomas a renouvelé le GO exact : la capture
`20260822-211633-g4-k1-control-calibration-ui-v1` a obtenu le préflight frais,
la pose et deux validations vertes. L'API est `idle`, le Z accepté vaut
`−0,04 mm`, la K1 reste `standby`, les cibles sont à zéro et les mouvements bas
sont désarmés. Après authentification humaine, le vrai rendu Chrome et un
rechargement complet ont confirmé l'API, les paramètres exacts, le seed
`−0,04 mm` restauré et les confirmations physiques volontairement décochées.
`CALIBRATION-UI-V1` est close.

L'audit de reprise navigateur a ensuite trouvé que le formulaire ne reprenait
pas le Z accepté et qu'une fermeture entre le mesh et le Z rendait la
confirmation « plateau libre » fausse mais désactivée. Le candidat hors
imprimante expose maintenant le Z accepté, réhydrate les paramètres depuis
l'état serveur et laisse les confirmations physiques accessibles ; le bouton Z
les exige explicitement. Les nouvelles empreintes doivent être figées avant GO.

`CALIBRATION-UI-CAMPAIGN-V1` est préparé hors imprimante comme gate séparée de
preuve, dépendante de l'UI posée et rendue. Son protocole couvre désormais les
quatre niveaux physiques : six meshes en `9 × 9`, `11 × 11`, `15 × 15`, puis six
meshes et le parcours Z complet en `6 × 6`. Les niveaux supérieurs sont annulés
depuis l'écran après capture de leur qualification, sans perdre leur profil.
Toute intervention console/Codex, septième passage sur un niveau ou relance
automatique invalide l'autonomie. Le validateur capture chaque niveau et exige
les quatre profils au contrôle final ; son plan local est vert.

Thomas a ensuite signalé l'écart de matrice : l'interface installée était
limitée à `6 × 6` alors que le contrat produit va jusqu'à `15 × 15`. Le GO exact
du delta `CALIBRATION-UI-MATRIX-V1` a été consommé par la capture
`20260822-222005-g4-k1-control-calibration-ui-matrix-v1`. Le préflight, le
déploiement et deux validations indépendantes sont verts. Seuls le core
Moonraker et deux fichiers statiques ont été remplacés après backup exact ; seul
le Moonraker dédié a été redémarré. Aucune calibration, chauffe, référence,
mesure, extrusion, commande CFS, impression ou écriture Z n'a eu lieu.

Le vrai rendu Chrome authentifié expose maintenant `6 × 6` Lagrange, puis
`9 × 9`, `11 × 11` et `15 × 15` bicubiques. Les trois tailles supérieures
forcent le bicubique et désactivent Lagrange. Un rechargement complet restaure
le défaut `6 × 6` Lagrange, le seed `−0,04 mm` et les confirmations physiques
décochées. `CALIBRATION-UI-MATRIX-V1` est close.

Le préflight réel, strictement en lecture seule, de
`CALIBRATION-UI-CAMPAIGN-V1` est vert sous la capture
`20260822-222450-g4-k1-control-calibration-ui-campaign-v1`. Il confirme l'UI
inactive, la K1 au repos, les cibles à zéro, le Z accepté et le profil rapide
présents, ainsi que l'absence attendue des profils `9/11/15`. Le GO de campagne
envoyé avant la correction de matrice n'est pas consommé, car le protocole a
changé depuis. La campagne physique n'est pas autorisée.

Le premier départ humain `9 × 9` a exposé un piège de reprise : après annulation
à `0/6`, `replace_existing=true` restait hydraté dans le formulaire. Une seconde
reprise l'a donc renvoyé. Les deux tentatives ont été annulées avant toute
mesure ; le second arrêt de sécurité a été cliqué par Codex sur une tentative
déjà invalide. Les contrôles ont confirmé `standby`, cibles zéro, stockage Z
`ok`, Z accepté `−0,04 mm`, chemin `committed`, profil `6 × 6` présent et aucun
profil `9 × 9`.

`CALIBRATION-UI-RETRY-SAFETY-V1` est préparé comme correction statique séparée.
Après une reprise incomplète, il réinitialise une seule fois le remplacement et
la confirmation de plateau, tout en permettant ensuite un remplacement
volontaire. Son write-set est le seul `app.js`; aucun service, chauffage,
homing, mouvement, mesh ou Z n'est appelé. Les 179 tests sont verts et le
préflight réel de la capture
`20260822-231240-g4-k1-control-calibration-ui-retry-safety-v1` est vert.
L'autorité globale explicite du goal a couvert sa pose sans nouveau GO. Le même
identifiant a obtenu le déploiement et deux validations vertes. Seul `app.js` a
été remplacé après backup exact ; aucun service n'a été redémarré et aucune
action physique n'a eu lieu. Le vrai rendu reste à valider après authentification
humaine sur le tunnel neuf `127.0.0.1:4410`, isolé du cache Mainsail observé sur
`4409`.

Le tunnel `4410` a ensuite été recréé et son ancien processus en doublon retiré.
Les fichiers distants sont toujours présents et `app.js` porte exactement
l'empreinte du correctif. Le premier nouveau préflight de campagne a exposé un
faux KO local : il exigeait `idle`, alors que les deux arrêts avant toute mesure
laissent légitimement l'API en `cancelled`, `mesh_index=0`, backup disponible et
machine sûre. Le validateur accepte désormais uniquement soit un `idle` neuf,
soit ce cas de reprise borné à zéro mesure ; il refuse toujours une annulation
après le début des meshes. Le test ciblé est vert et la capture
`20260822-233717-g4-k1-control-calibration-ui-campaign-v1` a obtenu
`PREFLIGHT_CALIBRATION_UI_CAMPAIGN_V1_OK`.

Thomas a lancé le niveau `9 × 9` depuis l'écran avec le remplacement décoché.
La chauffe `55/140 °C`, la stabilisation `200 s`, le nettoyage et le homing ont
réussi. La première grille a parcouru la machine puis la tâche s'est arrêtée à
`1/6` avec `Le mesh ne contient pas le nombre de lignes attendu.` L'état privé
contient zéro matrice exploitable. L'arrêt automatique a coupé les chauffes ;
le Z accepté `−0,04 mm`, le profil robuste `6 × 6`, le stockage `ok`, le chemin
`committed`, les deux CFS et le `standby` sont intacts.

L'audit du firmware exact a invalidé l'hypothèse dynamique d'ADR-010 : le module
Creality `prtouch_v3` remplace `BED_MESH_CALIBRATE` et utilise le
`[bed_mesh] probe_count` chargé au démarrage, resté à `6,6`. Son parcours
spiralé exige une matrice carrée impaire, avec le `6 × 6` stock déjà prouvé.
ADR-011 et le paquet séparé
`G4-K1-CONTROL-CALIBRATION-UI-PRTOUCH-MATRIX-V1` ajoutent un adaptateur borné :
changement atomique après backup et avant chauffe, restart Klipper, relecture
de la valeur chargée, puis restauration après coupure des chauffes. Sa pose ne
touche pas `printer.cfg` à la pose et redémarre seulement le Moonraker dédié.
La capture `20260823-001724-g4-k1-control-calibration-ui-prtouch-matrix-v1` a
obtenu le déploiement et deux validations vertes. L'essai vide a ensuite été
restauré exactement : phase `rolled_back`, backup reconnu, `printer.cfg` de
base, Z `−0,04 mm`, profil `6 × 6`, runtime et chauffes conformes.

`G4-K1-CONTROL-CALIBRATION-UI-PRTOUCH-PRESETS-V1` retire le choix `4 × 4`
incompatible, conserve `3/5/6/9/11/15` et garde le refus serveur des matrices
paires. Le premier transfert a restauré automatiquement les deux fichiers après
un défaut de validation locale. La capture corrigée
`20260823-003755-g4-k1-control-calibration-ui-prtouch-presets-v1` a obtenu le
déploiement et deux validations vertes, sans restart ni action physique. Les 191
tests sont verts, avec 3 ignorés connus. Le préflight de campagne sous
`20260823-002500-g4-k1-control-calibration-ui-campaign-v1` est vert ; à ce stade
historique, la K1 était inactive et attendait le départ écran `9 × 9` avec une
confirmation fraîche du plateau libre.

Le départ `9 × 9` suivant, campagne
`20260823-004305-421-calibration-ui-v1`, a chargé `probe_count=9,9` mais conservé
`algorithm=lagrange`. Klipper a refusé cette combinaison au démarrage avec
XS3002, avant toute chauffe, homing ou mesure. Après la garde bornée, le rollback
automatique a restauré `6,6 + lagrange`. La campagne est `failed` à `0/6`,
Klipper est prêt, les chauffes sont à zéro, le Z `−0,04 mm`, le profil rapide,
le stockage et les deux CFS sont conformes.

Le candidat séparé
`G4-K1-CONTROL-CALIBRATION-UI-PRTOUCH-BED-MESH-V2` remplace seulement le
composant prtouch déjà installé. Il commute, vérifie et restaure atomiquement
`probe_count + algorithm`; `9/11/15` utilisent bicubique et `6` revient à
Lagrange. La première validation ne contrôlait pas `failed_components` : elle a
donc laissé passer un composant refusé parce que la K1 omet la ligne
`algorithm` lorsque `lagrange` est implicite. Aucun chauffage ni mouvement n'a
eu lieu. La révision corrigée conserve exactement cette absence au rollback et
vérifie le chargement réel. La capture
`20260823-012755-g4-k1-control-calibration-ui-prtouch-bed-mesh-v2-r2` a obtenu le
préflight, le déploiement et deux validations vertes ; `server/info` donne
`failed_components=[]` et `warnings=[]`. Le préflight complet
`20260823-013151-g4-k1-control-calibration-ui-campaign-v1` est vert. La K1 attend
le nouveau départ écran `9 × 9`.

Le départ suivant a créé la campagne
`20260823-021858-540-calibration-ui-v1`. Le journal exact montre
`g29_cnt=36`, puis `IndexError: list index out of range` dans
`prtouch_v2_wrapper.py` avant le point 37. Le contrôleur a donc échoué à
`mesh_index=1` sans matrice complète. L'arrêt et le rollback API ont restauré
`standby`, cibles zéro, axes non référencés, deux CFS conformes, Z accepté
`−0,04 mm`, stockage `ok` et profil robuste `6 × 6`.

La configuration usine expose trente-six tables de compensation par point. La
correction locale retire donc `9/11/15`, impose `6 × 6 + lagrange` et ramène le
compteur quotidien de six meshes à un seul. FIRST-CALIBRATION-V2 conserve sa
valeur de qualification initiale à six passages. Aucun changement
`pr_version`, retrait de tables usine ou autre contournement communautaire n'est
retenu.

Les tests hors imprimante sont verts : 220 réussites et 3 ignorés connus.
PRTOUCH-BED-MESH-V2, MATRIX-V1, RETRY-SAFETY-V1 et PRTOUCH-PRESETS-V1 ont été
validées séparément sur la K1. Après correction de deux faux KO locaux de chaîne
de manifests, le validateur CAMPAIGN-V1 renforcé a obtenu
`PREFLIGHT_CALIBRATION_UI_CAMPAIGN_V1_OK` sous la capture `20260823-171803`.
CAMPAIGN-V1 reste la seule gate quotidienne non exécutée physiquement.

The Orca cutover remains a later atomic gate. This runtime slice intentionally
keeps the active Orca profile, `START_PRINT` and the legacy `+0.27 mm`
post-processor unchanged.

Le 26 août, Thomas a ensuite choisi explicitement `CFS1 / slot A`, Geeetech PLA
noir. Une première commande sans engagement CFS n'a produit aucun débit. La
séquence CFS suivante a engagé le filament et obtenu une purge visible, mais
elle a imposé `220 °C` malgré une demande `190 °C`, puis référencé X/Y. Le
plateau, resté haut, a bloqué la zone du mécanisme arrière et la purge s'est
faite sur le plateau. Thomas n'a constaté aucun dommage visible.

La récupération a refait le homing proprement, contrôlé les butées X/Y et validé
à froid la position stock de purge `X=185,5 / Y=305 / Z=30 mm`. Thomas a confirmé
que `30 mm` est largement suffisant. Deux essais directs ont ensuite utilisé une
ancienne adresse DHCP et ont faussement fait conclure à une perte du lien.

La connexion canonique `k1max-root` a été requalifiée puis fixée localement sur
la réservation DHCP stable, avec vérification stricte de clé conservée par
`HostKeyAlias`. La relecture fraîche confirme `standby`, cibles zéro, robuste
chargé, Z accepté `−0,04 mm`, axes `xyz` et tête à la position sûre. L'adresse
privée reste dans la configuration locale ignorée ; elle n'est pas publiée.

ADR-017 remplace le problème « température CFS » par une frontière complète à
six invariants : buse, plateau, Z accepté, origine Z, mesh et axes référencés.
Le paquet `CFS-BOUNDARY-GUARD-V1` est validé hors imprimante et refuse la trace
réelle. Il n'autorise aucune pose ni action K1. La joignabilité courante est
verte, mais le Z/mesh transitoire exact pendant l'incident reste inconnu : une
relecture ultérieure de l'état sûr ne recrée pas cet état passé.

`CFS-BOX-WRAPPER-AUDIT-V1` est maintenant clos en lecture seule. Le binaire
capturé correspond à l'empreinte historique et son en-tête confirme un module
partagé ELF 32 bits MIPS little-endian. La fenêtre exacte de 12 800 lignes
prouve l'ordre : géométrie interne, choix matière `220 °C`, cible réelle
`220 °C`, puis purge qui conserve encore son argument `190 °C`. Le plateau est
resté à cible zéro pendant ce passage précis. Aucun G-code, mouvement, chauffage,
ordre CFS, restart ou fichier distant n'a été produit pendant l'audit.

ADR-018 ferme l'adaptateur stock. `BOX_EXTRUDE_MATERIAL` est refusée ;
`BOX_EXTRUDER_EXTRUDE` et `BOX_MATERIAL_FLUSH` restent non qualifiées faute de
preuve isolée. Le contrat hors imprimante conserve une liste de primitives
appelables vide et `deployment_candidate=false`.

`G4-K1-CONTROL-CFS-DYNAMIC-TEMP-ROUTING-V1` est maintenant close hors
imprimante. La base matière reste un filet statique, la réaffirmation post-`T`
une défense et l'interception de `get_material_target_temp` est refusée faute de
point d'extension stable et de séparation géométrique. ADR-020 choisit
`minimal_separate_filament_owner` avec un ticket par phase, une route fraîche
consommable une fois, des cibles distinctes de retrait/chargement/purge et les
six invariants inchangés. Le simulateur obtient `25/25` sur les deux CFS,
first/normal, filament engagé, chargement, changement, refill, runout,
pause/reprise, annulation et arrêts sûrs.

Ce résultat ne contient aucun transport K1 et reste
`deployment_candidate=false`. Il a ouvert uniquement la branche hors imprimante
`G4-K1-CONTROL-CFS-MINIMAL-OWNER-PROTOCOL-V1`. Aucune pose ni reprise physique
n'a été ouverte.

`G4-K1-CONTROL-CFS-MINIMAL-OWNER-PROTOCOL-V1` est maintenant close en KO
borné hors imprimante. Les quatre sources privées gardent leurs empreintes et
le binaire n'a été ni chargé, ni importé, ni exécuté. La carte nettoyée montre
des requêtes sur les adresses 1 et 2, mais une seule route d'effet `T1A` sur
l'adresse 1, slot A.

Retrait, coupe, purge isolée, B/C/D, effets sur le second CFS, intégrité de
trame, resynchronisation et exclusion du propriétaire stock restent non
prouvés. La liste appelable est vide. L'émulateur obtient `25/25` en bloquant
les doublons, pertes, réponses tardives, reconnexions et routes périmées. Ce
vert qualifie le refus, pas un protocole matériel. Aucune connexion K1, aucun
transport et aucun candidat de pose n'ont été créés.

`G4-K1-CONTROL-CFS-MINIMAL-OWNER-EVIDENCE-V1` est ensuite close en KO borné
hors imprimante avec une avancée : un ancien journal contient le retrait stock
`T1A`, ses deux requêtes `0x11`, deux réponses réussies, le timeout de 150
secondes et le capteur local passant de présent à libre. Le journal court étant
le préfixe exact du journal long, une seule observation est comptée.

Le CRC-8 public au polynôme `0x07` correspond à la réponse capturée. La requête
complète sur le fil, l'exclusion du propriétaire constructeur, B/C/D, le second
CFS, coupe, purge, arrêt et reprises après faute restent manquants. La source
publique détaillée utilise une autre table de commandes et n'est pas une preuve
du binaire local. La liste appelable reste vide et le protocole de capture
passive avait alors seulement été préparé ; sa gate réelle est maintenant close
ci-dessous.

`G4-K1-CONTROL-CFS-MINIMAL-OWNER-PASSIVE-CAPTURE-V1` est maintenant close. La
capture elle-même est OK : l'observateur n'a rien écrit sur le bus série, la
route fraîche était `T1A`, la macro constructeur `BOX_QUIT_MATERIAL` a terminé
et les deux phases de retrait ont répondu. Le premier CFS est passé de filament
`A` à aucun filament engagé, et les trois configurations contrôlées sont
restées identiques.

La promotion du protocole reste KO borné. La K1 a demandé `220 °C` puis a laissé
cette cible active après la fin. Une commande `%20` mal encodée a produit un
G-code inconnu malgré la réponse HTTP `ok`; `TURN_OFF_HEATERS` a ensuite ramené
réellement les cibles à zéro. Le capteur de la tête reste actif, donc le segment
après le cutter est encore présent. La coupe n'a pas de confirmation physique
indépendante. Les trames complètes, l'exclusion du propriétaire stock, les
autres routes et les fautes restent non qualifiées. `callable_messages=[]`.

La branche suivante proposée est
`G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-V1`, hors imprimante seulement. En langage
courant : encadrer la commande Creality avec des vérifications avant/après et
un arrêt systématique des chauffes, sans parler directement aux moteurs du CFS.

`G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-V1` est maintenant close hors imprimante.
Le contrôleur refuse sans effet une machine occupée, deux CFS non confirmés, une
commande active ou une route ambiguë. Après une tentative unique de
`BOX_QUIT_MATERIAL`, il exige la fin stock, la route libérée et la commande CFS
vide, puis demande une fois `TURN_OFF_HEATERS` et vérifie les deux consignes à
zéro. La réponse HTTP seule ne suffit jamais et aucun retry automatique
n'existe. Le paquet n'a aucun transport K1 ni candidat de pose.

La branche suivante proposée est
`G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-LIVE-PREFLIGHT-V1`. En langage courant :
se connecter uniquement pour lire les vrais champs de la K1 et vérifier qu'ils
correspondent au contrat, sans envoyer de G-code, chauffer, retirer du filament
ou installer un fichier. Cette connexion exige un nouveau GO exact.

`G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-LIVE-PREFLIGHT-V1` est maintenant close en
lecture seule. Deux états stables montrent Klipper prêt, la machine `standby`,
`T1/T2` connectés, `t_command` vide, les cibles à zéro et aucune route engagée.
Les configurations sont inchangées. Aucun G-code, fichier distant, service ou
effet physique n'a eu lieu.

La K1 n'expose aucun champ direct `stock_unload_state` et la capture historique
montre que `t_command` était resté vide pendant le retrait. Le garde a donc été
corrigé : le succès demande le retour sans erreur de la requête, la route
réellement libérée, `t_command` vide et les chauffes confirmées à zéro. L'état
courant est `BLOCKED_NO_ENGAGED_ROUTE`.

`G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-ADAPTER-OFFLINE-V1` est maintenant close
hors imprimante. L'adaptateur convertit une réponse K1 déjà nettoyée vers les
huit champs du garde sans réseau, processus ou commande. Une route absente et
un second CFS déconnecté sont traduits pour permettre un refus normal du garde ;
plusieurs routes, une unité incohérente, un champ absent ou une température
invalide sont refusés immédiatement.

Les dix exemples synthétiques ne contiennent aucune identité matérielle. La
matrice obtient `10/10`, les tests ciblés `17/17` et la suite complète `429`
tests exécutés, `426` verts et `3` ignorés connus. Aucun accès K1, G-code,
chauffe, mouvement, retrait, service ou fichier distant n'a eu lieu.

La branche suivante proposée est
`G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-ADAPTER-LIVE-READ-ONLY-V1`. En langage
courant : lire un état K1 frais, retirer les identités avant la traduction et
vérifier uniquement le résultat, sans appeler le chemin d'effet du garde.

Cette gate est maintenant close OK en lecture seule. La capture privée
`20260827-110102-g4-k1-control-cfs-stock-unload-guard-adapter-live-read-only-v1`
contient deux lectures stables. `sn` et `uuid` sont retirés par projection sur
liste blanche avant l'adaptateur ; tout champ nouveau ferme la validation. Les
deux adaptations donnent `T1/T2` connectés, aucune route, commande CFS vide,
cibles zéro et `BLOCKED_NO_ENGAGED_ROUTE`. Les trois configurations gardent
leurs empreintes exactes.

Les tests ciblés obtiennent `61/61` et la suite complète exécute `443` tests,
dont `440` verts et `3` ignorés connus.

La réponse fraîche prouve aussi la valeur texte `None` pour les unités non
provisionnées `T3/T4`. Elle est désormais reconnue comme inactive, sans accepter
d'autres états inconnus. Le garde n'a pas été importé ni appelé. Aucun G-code,
fichier distant, service, chauffage, mouvement ou retrait n'a eu lieu ; aucun
transport ou candidat de pose n'existe.

`G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-TRANSPORT-OFFLINE-V1` est maintenant close
OK hors imprimante. La couche simulée accepte uniquement
`BOX_QUIT_MATERIAL` et `TURN_OFF_HEATERS`, chacune au plus une fois. Un timeout,
une coupure ou un retour ambigu rend l'effet inconnu et interdit de renvoyer la
même commande. Les `13/13` scénarios sont verts. Aucun connecteur réel, réseau,
processus, G-code ou candidat de pose n'existe.

`GOAL-P4-OFFLINE-CYCLE-CFS-V1` est maintenant terminé. La machine d'états pure
couvre les `27/27` scénarios canoniques du démarrage à la fin, y compris
filament correct, absent ou incorrect, changements, runout, pause, reprise,
annulation, reboot et action séparée de désengagement. Le plan futur épingle
trois sources, trois destinations, les sauvegardes, le rollback et sept petites
tranches avec présence humaine, mais contient zéro commande distante. Les tests
ciblés du cycle obtiennent `20/20` et la suite complète exécute `476` tests,
dont `473` verts et `3` ignorés connus.

Le prochain Goal unique est `GOAL-P4-K1-READ-ONLY-QUALIFICATION-V1`. En langage
courant : se connecter pour comparer des états et délais frais au modèle local,
sans envoyer de commande, écrire de fichier ou provoquer un effet. Cette
connexion exige une autorité séparée ; elle n'est pas ouverte par le Goal 1.

Le pilotage macro est maintenant regroupé dans `GOALS.md`. Quatre grandes
sessions y couvrent successivement le système hors imprimante, sa vérification
réelle sans effet, les qualifications physiques supervisées et la bascule vers
le fonctionnement quotidien. Ce regroupement ne crée aucun Goal Codex et ne
change aucune autorité de connexion, de pose ou d'action physique.

Thomas explicitly rejected further sacrificial print campaigns on 2026-08-21.
The V3 + PATHS-V1 observation remains useful coexistence evidence but no longer
blocks offline product construction. L'autorité globale du Goal couvre la
campagne de calibration dans la tâche active et son préflight est désormais
vert. La production et le Goal 4 restent fermés.

Do not remove or disable the current Orca `+0.27 mm` post-processor. Its
retirement remains atomic with the later proven machine/Orca replacement.

Mise à jour du 28 août 2026 : les Goals 1 et 2 sont clos. Le Goal 3 reste en
cours à `2/7` exigences physiques passées. Le nettoyage automatique est clos
KO et remplacé par le nettoyage manuel obligatoire. Le `11 × 11` est le meilleur
profil actuel, mais aucun profil n'est qualifié robuste.

ADR-032 choisit K1 Control comme propriétaire complet du cycle CFS au-dessus de
petites primitives stock qualifiées séparément. Le préflight S12 a confirmé en
lecture seule le chargeur, le binaire, les commandes, les rappels, les deux CFS
et la valeur stock d'auto-remplacement à `1`, sans paire identique réelle.

`G4-K1-CONTROL-CFS-OWNER-CORE-OFFLINE-V1` est maintenant clos OK. Le moteur pur
obtient `21/21`, les tests ciblés `21/21` et la suite complète exécute `654`
tests, dont `651` verts et `3` ignorés connus. Il modèle un seul propriétaire,
les départs conserver/charger/changer, un remplacement identique entre les deux
CFS, l'absence de retry, le refus des rappels stock et la restitution exacte de
la valeur précédente. Avant une reprise, il compare aussi le contexte complet
de pause au lieu d'accepter un simple indicateur. Toutes ses intentions restent
non exécutables. Aucune connexion K1, commande, chauffe, mouvement, écriture
distante ou action CFS n'a eu lieu.

`G4-K1-CONTROL-CFS-OWNER-EXCLUSION-GUARD-OFFLINE-V1` est maintenant clos OK.
Sa matrice obtient `25/25`, ses tests ciblés `15/15` et la suite complète
exécute `669` tests, dont `666` réussis et `3` ignorés connus. Le garde pur
mémorise la valeur stock, borne désactivation et restauration à une tentative, exige deux
lectures stables et ferme toute issue ambiguë sans retry. Toutes les intentions
restent non exécutables. Aucune connexion K1, commande, chauffe, mouvement,
écriture distante ou action CFS n'a eu lieu.

La prochaine mission proposée est
`G4-K1-CONTROL-CFS-OWNER-EXCLUSION-GUARD-LIVE-READ-ONLY-V1`. Elle vérifiera la
forme de deux lectures fraîches et nettoyées sans appeler le garde ni produire
d'effet. Elle exige une autorité distincte de connexion en lecture seule ; le
premier essai réel restera une autre gate avec Thomas devant la K1.

## Not authorised yet

- Helper Script installation.
- `G4-K1-CONTROL-FOUNDATION-V1` forever: preflight KO, never deployed, name closed.
- `G4-K1-CONTROL-FOUNDATION-V2` forever: real attempts rolled back, name closed.
- Any reinstall, correction or extension of the completed
  `G4-K1-CONTROL-FOUNDATION-V3-PATHS-V1` package.
- Any other Mainsail, Fluidd, Moonraker or `K1 Control` installation/change.
- Toute nouvelle pose, correction ou suppression du runtime
  `G4-K1-CONTROL-Z-MESH-RUNTIME-V1` désormais installé.
- Toute commande de calibration Z/mesh, chauffe ou homing du runtime avant une
  gate séparée explicitement approuvée.
- Toute correction, repose ou suppression du chemin installé
  `G4-K1-CONTROL-CALIBRATION-PATH-V1`.
- Toute nouvelle exécution de `G4-K1-CONTROL-FIRST-CALIBRATION-V1`, gate close
  et consommée.
- Toute nouvelle exécution de `G4-K1-CONTROL-FIRST-CALIBRATION-V2`, gate validée,
  consommée et close.
- Toute correction, repose ou suppression de l'interface
  `G4-K1-CONTROL-CALIBRATION-UI-V1` désormais installée.
- Toute correction, repose ou suppression du delta
  `G4-K1-CONTROL-CALIBRATION-UI-MATRIX-V1` désormais installé.
- Tout lancement de calibration depuis l'UI avant le préflight CAMPAIGN-V1
  accepté et vert.
- BTT Eddy preparation, installation, firmware or calibration.
- Firmware downgrade or replacement.
- Any SSH write other than the completed `G4-SSH-KEY` deployment.
- Service restart or reboot initiated by an agent.
- Macro or configuration modification.
- Z, mesh, temperature or CFS tuning.
- Any static material-specific CFS temperature candidate.
- Toute pose, tout transport K1 ou tout essai physique issu de
  `G4-K1-CONTROL-CFS-DYNAMIC-TEMP-ROUTING-V1`, qui reste une conception hors
  ligne non déployable.
- Toute utilisation d'une trame de
  `G4-K1-CONTROL-CFS-MINIMAL-OWNER-PROTOCOL-V1` : sa liste appelable est vide
  et sa gate est close en KO borné.
- Toute utilisation des trames observées par
  `G4-K1-CONTROL-CFS-MINIMAL-OWNER-EVIDENCE-V1` : elles restent historiques,
  non isolées et non appelables.
- Toute nouvelle connexion ou répétition de
  `G4-K1-CONTROL-CFS-MINIMAL-OWNER-PASSIVE-CAPTURE-V1`, désormais close et
  consommée.
- Toute connexion K1, pose ou essai physique de
  `G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-V1`, désormais clos hors imprimante.
- Toute connexion de
  `G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-LIVE-PREFLIGHT-V1` sans son GO exact ;
  cette gate est maintenant close et son GO consommé.
- Toute connexion ou action physique de
  `G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-ADAPTER-OFFLINE-V1`, désormais close
  hors imprimante et sans transport.
- Toute connexion, tout G-code ou essai réel issu de
  `G4-K1-CONTROL-CFS-STOCK-UNLOAD-GUARD-TRANSPORT-OFFLINE-V1` et
  `GOAL-P4-OFFLINE-CYCLE-CFS-V1`, désormais clos hors imprimante.
- Toute connexion, commande, pose ou qualification physique issue de
  `G4-K1-CONTROL-CFS-OWNER-CORE-OFFLINE-V1`, désormais clos hors imprimante ;
  ses intentions ne sont pas exécutables.
- Toute connexion, commande ou action K1 issue de
  `G4-K1-CONTROL-CFS-OWNER-EXCLUSION-GUARD-OFFLINE-V1`, désormais clos hors
  imprimante et sans transport.
- Toute connexion de
  `G4-K1-CONTROL-CFS-OWNER-EXCLUSION-GUARD-LIVE-READ-ONLY-V1` sans une nouvelle
  autorité explicite ; même autorisée, cette gate ne pourra envoyer aucune
  commande ni appeler le chemin d'effet.
- Toute répétition ou extension de
  `GOAL-P4-K1-READ-ONLY-QUALIFICATION-V1`, désormais clos ; son ancienne
  autorité de lecture seule est consommée.
- Any import or change of Orca fields on the workstation profile.
- `G4-ZSAFE-START-V1` forever: this rejected name cannot receive a GO.
- Any future `K1-CONTROL-V1` deployment until a new exact G4 package exists and
  receives its own explicit approval.
- Toute réutilisation des commandes brutes de la purge CFS du 26 août.
- Toute pose ou tout essai du candidat d'adaptateur CFS tant que sa liste de
  primitives appelables reste vide.

## Current blockers

- Le couple Orca réellement sélectionné est maintenant capturé directement
  depuis OrcaSlicer `2.4.2`, avec les quatre empreintes machine/processus. Le
  départ ancien, le changement vide et le post-traitement actif
  `--start-z-offset 0.27` sont prouvés. La bascule atomique reste à construire,
  mais l'identité du profil actif n'est plus un blocage.
- The PETG G-code has no matching `P1-PETG.3mf` in the intake.
- Recovery artefacts and procedure have not been matched locally to the exact revision.
- The core `BOX_*` state machine is compiled and no readable source matched to
  the exact local binary has been found.
- The literal registration of `ACCURATE_HOME_Z` was not found in readable Python, although the underlying `G28` and PR Touch path is mapped.
- Parts of `ACCURATE_HOME_Z` remain non-observable, although pressure advance ownership is now measured.
- The corrected P5 cannot distinguish temperature ownership after its change
  because both the second filament and the stock CFS request `220 °C`.
- The large historical Z shifts have not been reproduced, although the late
  application and end-of-print erasure mechanisms are now directly proven.
- Long-run memory headroom and per-service use still need proof; the one-shot
  read-only capture confirms only the baseline.
- The exact Creality Klipper commit is unknown; the newly captured exact
  `bed_mesh.py` remains the implementation authority for the mesh adapter.
- The captured `save_variables.py` was rejected for final persistence because it
  rewrites directly. The original atomic store has now completed a real atomic
  write and final validation through FIRST-CALIBRATION-V2.
- Persistent named mesh commit is mapped and proven: the robust deterministic
  profile is retained without `K1_TRANSIENT`, and FIRST-CALIBRATION-V2 is closed.
- Every reference-changing Creality calibration path must be detected or
  wrapped so that an old accepted Z cannot survive a real recalibration.
- The compiled `BOX_*` owner contains or triggers a temperature write that the
  command `BOX_MATERIAL_FLUSH TEMP=190` did not prevent: `220 °C` was observed.
  The same boundary triggered X/Y homing. The exact binary and logs have now
  been inspected statically, but the protocol still lacks unload, cut, isolated
  purge, second-CFS effects, frame integrity and stock-owner exclusion proof.
- The pinned Moonraker/Mainsail package and its file-manager roots completed the
  retained coexistence observation and the final read-only validation.
- The historical transient Mainsail `Base` mesh is no longer current;
  FIRST-CALIBRATION-V2 retained the qualified profile
  `k1_p001_t055_r001_n06x06`.
- The real `K1 Control` adapter and offline Z/mesh guards exist. START_PRINT,
  Orca and CFS integration remain intentionally absent until their atomic
  contracts and rollback are complete.
- Standard daily calibration autonomy is reached. Advanced mesh autonomy is
  still absent until K1 Control can regenerate the composite and create, edit,
  qualify and roll back derived profiles without Codex.
- Production autonomy remains absent until the atomic Orca/START_PRINT cutover,
  removal of the legacy `+0.27 mm`, CFS temperature ownership and G5 proof.

## Exit condition for this phase

P3 has reached its exit condition. The P4 foundation slice is installed,
observed and retained. The three failed Z/mesh attempts are completely rolled
back. The corrected runtime is now installed and independently validated; its
empty state remains fail-closed until a separately authorised calibration.

## Mise à jour 2026-08-28 — exclusion propriétaire CFS live V1

`G4-K1-CONTROL-CFS-OWNER-EXCLUSION-GUARD-LIVE-READ-ONLY-V1` est close avec le
verdict `CLOSED_READ_ONLY_BLOCKED_CONNECTION_EPOCH_AND_EFFECTIVE_Z_SOURCE`.
Exactement deux lectures nettoyées ont montré un état stable, `T1/T2`
connectés, aucune route, chauffes zéro, profil `11 × 11` actif et configurations
inchangées. Aucun effet n'a eu lieu.

La projection ne peut pas ouvrir le garde : l'époque de connexion n'est pas
observable et la vraie valeur Z acceptée n'est pas exposée. `homing_origin` ne
la remplace pas. V1 est consommée et ne doit pas être rejouée. La prochaine
mission unique est
`G4-K1-CONTROL-CFS-OWNER-OBSERVABILITY-ADAPTER-OFFLINE-V2`, hors imprimante.

## Mise à jour 2026-08-28 — observabilité V2 et exclusion réelle

L'adaptateur V2 obtient `12/12` scénarios et distingue une connexion Moonraker
persistante des transitions CFS rapportées. Il lit le vrai Z accepté dans
`KCTRL_STATE` et refuse toute substitution par `homing_origin`.

La capture live
`20260828-194319-g4-k1-control-cfs-owner-observability-live-read-only-v2`
qualifie cette projection sans effet. La capture
`20260828-195248-g4-k1-control-cfs-owner-exclusion-guard-live-effect-v1`
qualifie ensuite une désactivation exacte `1 -> 0` et une restauration exacte
`0 -> 1`, une tentative chacune et deux preuves stables après chaque commande.
Le verdict est `CLOSED_OK_EXCLUSION_AND_EXACT_RESTORE_QUALIFIED`.

L'état final est `standby`, chauffes zéro, axes libérés, `T1/T2` connectés,
aucune route, Z accepté `−0,04 mm`, mesh `11 × 11` et configurations inchangées.
Aucun filament, mouvement, fichier distant ou service n'a été touché. Les
captures sont consommées. Cette ancienne prochaine tranche a depuis été
installée, puis invalidée physiquement par R5.

## Mise à jour 2026-08-29 — incident R5 et pilotage caméra

Le run `20260829-goal3-thermal-r5-run-6174bcc` est clos KO sans retry. Thomas a
observé la purge hors du bac, l'absence du mouvement de décrochage et une
impression proche de `10 mm` au-dessus du plateau. L'annulation finale est
confirmée : état `cancelled`, cibles buse/plateau à zéro, axes libérés, tête
haute, `11 × 11` actif et aucune route CFS engagée.

ADR-033 remplace la partie « sans brosse » du départ possédé. Le candidat R3
reste hors imprimante et impose : référence grossière, purge dans le bac,
mouvement E4, image caméra propre, référence Z précise, ligne hors plateau,
seconde image, puis modèle. Le document 49 répartit clairement le travail entre
Codex et Thomas et prépare une future calibration Z assistée par image.

La tranche corrective suivante était
`G4-K1-CONTROL-CAMERA-REFERENCE-LIBRARY-AND-R3-COLD-VALIDATION-V1`, hors
imprimante puis à froid seulement. Elle doit construire le pilote caméra simple,
relire le candidat R3 et prouver ses deux pauses sans chauffe, extrusion ni
mouvement physique. Elle est maintenant close dans la mise à jour ci-dessous.
Le LiDAR reste hors périmètre.

## Mise à jour 2026-08-30 — pilote caméra et validation froide R3

`G4-K1-CONTROL-CAMERA-REFERENCE-LIBRARY-AND-R3-COLD-VALIDATION-V1` est close
avec `CLOSED_OK_CAMERA_READ_ONLY_AND_R3_COLD_VALIDATED`. Le pilote a résolu
`k1max-root`, pris une image fraîche `1280 × 720` par un seul `GET`, validé sa
netteté et extrait les zones buse, bac et plateau. Les trois comparaisons avec
`SAFE_IDLE_PARK` restent proches, puis la revue visuelle confirme seulement la
tête haute, le plateau descendu et l'absence d'activité visible. Aucune décision
sémantique automatique n'est produite.

La bibliothèque garde exactement une référence acquise : `SAFE_IDLE_PARK`.
Les cinq autres références restent absentes. La validation froide prouve les
deux blocages caméra, l'usage exclusif de `PAUSE_BASE/RESUME_BASE` et l'arrêt des
chauffes sur timeout sans confirmation d'image. Les `16` blocs Jinja de R3 ont
été parsés sur le Python existant de la K1 via stdin, sans fichier distant ni
G-code.

R3 reste hors imprimante. La prochaine gate chaude est fermée tant que Thomas
n'a pas réellement nettoyé la buse, nettoyé et libéré le plateau, puis réengagé
`T1A` avec la fonction officielle.

## Mise à jour 2026-08-31 — cycle intégré clos KO et confiné

Le candidat de cycle quotidien a été posé avec sélection explicite du G-code,
UI Mainsail, orchestration et fin propriétaire. Deux défauts sans effet ont
d'abord été corrigés : compatibilité du FileManager Moonraker Creality et noms
de macros sans chiffre interne.

Le premier effet réel s'est ensuite fermé KO pendant la réassociation du
filament physique `T1A`. `BOX_EXTRUDE_MATERIAL` a référencé X/Y, annoncé
`flush_temp: 220`, dépassé `220 °C`, vidé le mesh puis échoué sans engager la
route. Aucun chargement qualifié, retrait, nettoyage, palpage, purge ou départ
d'impression n'a suivi ; aucun retry n'a été lancé.

Les cibles sont revenues à zéro, le `11 × 11` a été restauré et la caméra
confirme un état visuel sûr. K1 Control est maintenant confiné avec
`authority_mode: offline`, `effects_enabled: false`, cycle `idle` et macros CFS
neutralisées. La K1 finale est `ready/standby`, buse proche de l'ambiante,
plateau froid, axes libérés, deux CFS connectés, aucune route et Z accepté
`−0,04 mm` intact.

Cette voie ne doit pas être rejouée. L'autonomie complète exige désormais un
propriétaire CFS borné qui ne délègue ni température ni géométrie à la primitive
stock. Une nouvelle gate intégrée est interdite avant une preuve de protocole
hors imprimante puis une qualification unique de chargement et de retrait.

## Mise à jour 2026-08-31 — propriétaire CFS direct vert hors imprimante

ADR-036 remplace la partie d'ADR-032 qui conservait des effets `BOX_*`. K1
Control possède maintenant directement les étapes CFS et ne garde du stock que
`auto_addr` et `serial_485` pour transporter les trames.

Le paquet `cfs-direct-owner-offline-v1` obtient `24/24` scénarios. Les trames
locales exactes de chargement et retrait sont encodées, `T1A..T2D` sont bornés,
les capteurs tête et après-cutter sont exigés, la température appartient à K1
Control, une route `T1A` perdue peut être réassociée sans moteur et deux cycles
complets passent sans retry. Aucun code tiers n'est copié.

Le cycle intégré attend désormais les preuves du propriétaire direct et ne
contient plus d'effet `BOX_*`. Le paquet installé sur la K1 reste cependant
confiné en mode `offline`; le nouveau propriétaire n'est ni posé ni
physiquement qualifié. La prochaine tranche est
`G4-K1-CONTROL-CFS-DIRECT-OWNER-INSTALL-DISABLED-V1`, sans chauffe, mouvement ou
effet filament.

## Mise à jour 2026-08-31 — candidat de pose désactivée prêt hors imprimante

Le paquet `cfs-direct-owner-install-disabled-v1` ajoute l'adaptateur Klipper
réel, la configuration `enabled: false`, six destinations distantes exactes,
un plan de backup/pose/validation/rollback et deux validateurs distants inertes.
Les `13/13` scénarios et `5/5` tests ciblés sont verts hors imprimante.

Dans l'état candidat, aucun objet série n'est pris, aucune commande stock n'est
remplacée et réassociation/chargement/retrait refusent avant leurs arguments.
Le futur mode actif est préparé mais non autorisé : dix-neuf entrées stock sont
alors bloquées, l'auto-remplacement doit déjà être à zéro et les deux CFS doivent
être connectés avant toute trame.

Le script de pose ne contient qu'un ajout de six fichiers, un include, un
`RESTART` Klipper et la remise du meilleur `11 × 11`; son rollback restaure le
`printer.cfg` exact et retire seulement ces fichiers. Le plan local est vert.
Aucune connexion K1, écriture distante, relance, chauffe, mouvement ou trame
CFS n'a eu lieu. La gate de pose reste ouverte et non autorisée.

## Mise à jour 2026-08-31 — propriétaire direct posé mais désactivé

La gate `G4-K1-CONTROL-CFS-DIRECT-OWNER-INSTALL-DISABLED-V1` est close OK sous
la capture `20260831-123137-g4-k1-control-cfs-direct-owner-install-disabled-v1`.
Une première tentative s'est arrêtée avant la copie du premier candidat parce
que le client Windows cherchait un serveur SFTP absent de la K1. Le rollback
automatique a restauré la base exacte, retiré toute destination candidate,
redémarré Klipper et remis le `11 × 11`; le préflight suivant était vert.

La reprise force le mode SCP compatible. Six fichiers et un include sont
maintenant présents. La validation intégrée et deux validations indépendantes
prouvent `enabled=false`, `phase=disabled`, transport série non pris, commandes
stock non remplacées, trois refus d'autotest et zéro trame CFS. Aucun chauffage,
mouvement, extrusion ou effet filament n'a eu lieu.

L'état final est `ready/standby`, cibles zéro, axes libérés, Z accepté
`−0,04 mm`, meilleur `11 × 11` actif, `T1/T2` connectés, commande stock vide et
aucune route logique. La pose est consommée. La prochaine gate unique est
`G4-K1-CONTROL-CFS-DIRECT-OWNER-PHYSICAL-LOAD-UNLOAD-V1`; elle devra activer le
propriétaire sous surveillance et qualifier un seul cycle direct `T1A`, sans
palpage, mesh, purge ou retry.

## Mise à jour 2026-09-02 — le Z accepté s'édite dans l'éditeur de maillage

L'éditeur de maillage (port `7130`) porte désormais le Z accepté du profil
affiché : la valeur enregistrée, la valeur en vigueur sur la machine, un champ
pour taper, un bouton pour reprendre la seconde, un bouton pour écrire.
L'écriture passe par `KCTRL_Z_SAVE`, qui reste l'unique écrivain ; le serveur
refuse d'avance un profil inconnu de Klipper, une valeur hors de ±2 mm ou une
valeur illisible, puis laisse la macro revérifier et répondre.

Chaîne complète prouvée sur la machine pendant l'impression de
`_CORPS_PLA_2h37m.gcode`, sans la perturber : lecture des deux valeurs, refus
d'un `Z=40`, refus d'un profil inconnu, refus lisible de la macro, et une
écriture réelle qui a réenregistré la valeur déjà en place — `0,04` — puis
retrouvée dans `k1-control-saved-vars.cfg`. Empreintes machine identiques au
dépôt. Doc 56, ADR-057.

Défaut corrigé en chemin : le refus d'une macro porte un vrai saut de ligne
dans son enveloppe JSON, que le parseur strict rejetait ; l'opérateur recevait
l'enveloppe entière au lieu de la phrase. L'enregistrement du maillage
bénéficie du même correctif.

La surextrusion à l'arrivée du remplissage sur les parois est diagnostiquée et
n'a rien à voir avec le maillage : `pressure_advance_smooth_time` vaut `0,040 s`
quand les rampes de freinage de la machine durent `0,029 s`, donc la correction
du Pressure Advance arrive en partie après la fin du trait. Le PA est déjà réglé
par filament — `0,03` imposé par le profil du trancheur. Aucune correction n'a
été appliquée : la calibration décisive est une impression. Doc 57.

## Mise à jour 2026-09-02 — les ondulations viennent du maillage

Le maillage `k1_p001_t055_r001_n11x11` en vigueur porte `0,076` à `0,082 mm`
d'ondulation crête à crête sur 60 mm de ligne droite, pour une hauteur de couche
de `0,200 mm` : 40 % de variation d'écrasement le long d'un même trait. 39 % de
ses écarts entre points voisins dépassent `0,030 mm`, la courbure locale monte à
`0,186 mm`. `fade_start: 5.0` applique ce maillage à 100 % jusqu'à 5 mm, donc la
même vague est rejouée sur vingt-cinq couches.

L'interpolation bicubique est hors de cause : la spline cardinale de Klipper a
été rejouée sur ce maillage, dépassement maximal `0,007 mm`.

La période de la vague est celle du maillage, 29 mm, ce qui explique qu'elle
n'apparaisse que sur les longs trajets. Les zones cassantes sont le bord gauche
(`x34`), le bord droit (`x266`) et une tache centrale autour de `x179`–`x208`
entre `y121` et `y208`.

Une plaque n'ondule pas de `±0,04 mm` tous les 29 mm : ce bruit est ajouté par
la mesure, soit par le palpeur — qui est la buse — soit par une feuille
magnétique qui ne repose pas à plat. Rien n'a été corrigé ; l'expérience qui
tranche est un repalpage après nettoyage. Doc 58.

## Mise à jour 2026-09-02 — les ondulations ne viennent pas du maillage

Longueur d'onde mesurée à la règle sur la pièce : **3 à 10 mm**. Les points du
maillage sont espacés de 29 mm, il ne peut rien produire de plus serré. Le
maillage est écarté ; le document 58 se trompait de cause.

L'input shaping en vigueur n'est pas un calibrage complet : `ei` à `57,2 Hz` sur
les deux axes, à 0,1 Hz près. La macro d'usine `inputshaper` ne lance
`SHAPER_CALIBRATE` que sur **Y**, et la macro `autotune_shapers` impose `'ei'`
avant toute mesure. La fréquence de X est une recopie de celle de Y, jamais
mesurée. L'accéléromètre `[adxl345]` est monté en permanence sur `nozzle_mcu` et
`[resonance_tester]` est configuré : la mesure de X ne demande aucun matériel.

Modifier le maillage n'a aucun effet sur l'input shaping — carte d'altitudes en
Z d'un côté, filtre de mouvement X/Y de l'autre. Le décalage du moteur Z non
plus, le Z n'étant pas filtré.

La disparition du défaut à la couche 4 n'est pas expliquée par la vibration :
`bottom_shell_layers: 3` fait qu'il n'y a plus de surface pleine à regarder à
partir de là, et `slow_down_layers: 3` fait de la couche 4 la **première** à
pleine vitesse — un défaut de vitesse y serait pire, pas absent.

Aucune mesure de résonance lancée, impression en cours. Les fréquences réelles
de X et Y restent inconnues. Doc 59.

## Mise à jour 2026-09-02 — input shaping mesuré sur les deux axes

Balayages réels à l'accéléromètre de tête, plateau vide, buse nettoyée.

| | Avant | Après |
| --- | --- | --- |
| X | `ei` à `57,2 Hz` | `ei` à `36,0 Hz` |
| Y | `ei` à `57,2 Hz` | `mzv` à `42,6 Hz` |

X était à 60 % de sa fréquence réelle : la valeur affichée était une recopie de
Y, produite par le code Creality qui annonce lui-même `copy_TestAxis_y_to_x`. À
270 mm/s, 36 Hz donne une ondulation tous les 7,5 mm, ce qui correspond aux 3 à
10 mm mesurés à la règle et au relief senti au doigt.

Le calibrage embarqué n'évalue qu'un seul filtre, `ei`, imposé par
`variable_autotune_shapers` dans `gcode_macro.cfg`. Les cinq filtres ont été
réévalués hors ligne sur les données brutes ; sur Y, `mzv` à `42,6 Hz` fait
mieux qu'`ei` sur tous les critères. Contrôle de méthode : `ei` sur Y retombe
exactement sur les chiffres annoncés par la machine.

Sur X, aucun filtre ne descend sous 14 % de vibrations résiduelles, et Y a perdu
11 % de fréquence depuis l'usine. Les courroies se sont détendues ; le réglage
appliqué améliore l'état actuel mais ne remplace pas une reprise de tension
suivie d'un nouveau balayage.

Piège découvert : `SHAPER_CALIBRATE` écrit dans `printer.cfg` sans qu'aucun
`SAVE_CONFIG` soit demandé. Sauvegarder avant, pas après.

Appliqué à chaud et écrit à la main dans le bloc `#*#`. Aucune impression
d'essai depuis : la preuve que le relief a disparu reste à faire. Doc 60.

## Mise à jour 2026-09-02 — deuxième série : courroies saines, resserrage utile

Après resserrage des vis par Thomas, quatre balayages : les deux axes et chaque
courroie CoreXY séparément.

Les courroies sont identiques à `0,3 Hz` près — `39,8` contre `40,1 Hz`, même
largeur de pic, même répartition d'énergie. Rien à retendre.

Le resserrage a servi : X est passé de `36,0` à `40,2 Hz`, l'énergie parasite
sous 30 Hz de `47,9` à `35,3 %`, et les cinq bosses larges se sont réduites à
une. Y est passé de `50,6` à `46,6 Hz` en `ei` ; la baisse n'est pas expliquée,
la première série était sur machine chaude et la seconde sur machine froide.

Il subsiste sur X un pic net à `14,0 Hz`, absent de Y (4,4 % d'énergie sous
30 Hz) et des deux courroies (1,3 et 1,5 %). Trop bas pour une courroie ou un
rail : une masse entière qui se balance latéralement — support, pieds, CFS,
panneaux. À 270 mm/s il produit des vagues de 19 mm, alors que le défaut mesuré
sur la pièce fait 3 à 10 mm : ce n'est pas lui qu'on voit, c'est le pic à 43 Hz.

En vigueur et dans `printer.cfg` : X `ei` à `40,2 Hz`, Y `mzv` à `39,0 Hz`,
vérifié dans la réponse de Klipper. `SHAPER_CALIBRATE` avait de nouveau écrit
seul dans le fichier (`46,6` recopié sur les deux axes), corrigé après coup.

Accélération conseillée : `3000` sur X, `4500` sur Y, contre `9500` dans le
profil du trancheur. Aucune impression d'essai depuis. Doc 61.

## Mise à jour 2026-09-02 au soir — clôture de session

Réglage en vigueur et écrit dans `printer.cfg` : input shaper X `ei` à
`40,2 Hz`, Y `mzv` à `39,0 Hz`. Maillage `k1_p001_t055_r001_n11x11` chargé,
Z enregistré `+0,040` — toujours pas remis à `0` alors que Thomas imprime à `0`.

L'écran envoie `CX_NOZZLE_CLEAR` de lui-même avant chaque départ, ce qui chauffe
le lit à `50 C` et brosse la buse. C'est la macro Creality avec ses valeurs par
défaut, pas notre `START_PRINT`, qui ne brosse pas et ne recalibre rien. Lancer
depuis l'écran reste la bonne méthode : c'est là que vit le popup de
correspondance des filaments.

Une impression tournait à la clôture : `_CaillouVisageGOBO_PLA_1h34m.gcode`,
7 mm de haut, 35 couches. C'est elle qui doit servir de preuve au nouveau
réglage, à juger à l'ongle sur les couches 2 et 3.

Incident : un `TURN_OFF_HEATERS` a été envoyé sur une machine crue au repos
alors que l'impression venait d'être relancée depuis l'écran. La buse est tombée
de `190` à `175 C` pendant la première couche avant rétablissement. Règle
ajoutée au HANDOFF : vérifier `print_stats.state` avant toute commande machine.

## Mise à jour 2026-09-09 — origine réelle du 220 °C imposé par le CFS

Le chargeur d'origine prend sa température dans `material_database.json`, à la
fiche de la matière de l'emplacement tiré, et pas dans le fichier tranché. La
fiche `00001 Generic PLA` portait `220` : d'où le 220 °C sur tous les PLA depuis
le début, y compris avec un fichier mono-filament. Départage par la vitesse
journalisée, `max_volumetric_speed: 14`, qui est celle de la fiche et pas celle
du fichier. Doc 67.

Conséquence à retenir : la température suit la matière de la bobine chargée, pas
la liste des filaments du travail. Un fichier à seize filaments dont un ABS ne
fera jamais charger du PLA à 260 °C.

Appliqué sur la machine le 9 septembre à 00:32 : fiche `00001` ramenée à `200`,
sauvegarde `material_database.json.kctrl-bak-20260909-003232`.

Écrit et testé hors imprimante, **pas encore chargé** : `_KCTRL_LOAD_GUARD`,
qui abaisse toute cible de buse au dessus de `EXTRUDER_TEMP + 15` pendant le
bloc CFS de `START_PRINT`. Une impression de 13 h tournait, et charger la
configuration demande un redémarrage de Klipper.

Reprise : quand la machine est libre, poser les deux `.cfg` en attente sur la
machine, redémarrer Klipper, lancer un départ et lire dans le journal
`get next material temp: 200` puis une cible qui ne dépasse jamais 205.

Les documents 30 et 54 sont corrigés sur ce point par le document 67.

## Mise à jour 2026-09-09 soir — zéro Z refait, tour d'avance de pression, et une découverte

**Zéro Z réglé et enregistré.** `z_k1_p001_t055_r001_n11x11 = 0.145` dans
`save_variables`, contre `0.05` avant. Valeur trouvée à la main par Thomas sur
un carré de 80x80 en une couche, acceptée entre +0.14 et +0.15. Aucun
`SAVE_CONFIG`. Vérifié appliqué : au départ suivant, `homing_origin[2]` passe
bien de `0.000` à `0.145`. Répétabilité du palpeur après changement de hotend :
étendue 0.046 mm, écart type 0.015 mm sur cinq contacts. Doc 69.

Piège documenté au passage, parce que je m'y suis trompé : **une buse trop
basse donne exactement l'image d'une buse bouchée**. Le plastique ne peut pas
sortir. Sur cette machine, `homing_origin.z` plus grand = plus d'espace, et
c'est le plateau qui descend.

**Avance de pression : tour imprimée, mesure à faire à la main.**
`kctrl-tour-avance-de-pression.gcode`, 50 mm de haut,
`TUNING_TOWER … FACTOR=0.002`, donc `PA = 0.002 x hauteur`. Impression terminée
à 100 %, état `complete`. Valeur en place avant mesure : `0.04`. Reste à lire
la hauteur où les angles sont nets, puis `SET_PRESSURE_ADVANCE` et édition à la
main de `pressure_advance` dans `[extruder]`.

**Découverte, mesurée deux fois : une fin d'impression *normale* efface
`tnn_map`.** Ce n'était pas connu — on croyait cela réservé à l'annulation, à
l'arrêt d'urgence ou au redémarrage firmware. Après la première couche d'essai
puis après la tour, `tn_data.json` est revenu avec `base_data` seul.
`KCTRL_CHECK` l'a attrapé avant le lancement de la tour
(`filament 1 (T1A) -> ? non associe`), remis en place par `KCTRL_SLOT`.
Conséquence : `KCTRL_CHECK` est à lancer avant **chaque** impression, et le
correctif à écrire est de mémoriser les seize paires dans `save_variables` au
lieu de la seule `T1A`. Doc 68 section 9.

**Preuve de bout en bout du correctif bobine.** Départ réel journalisé :
`K1 Control start: bed 55 C, nozzle 200 C, filament 1 du fichier (T1A) ->
emplacement T1B (table CFS), mesh k1_p001_t055_r001_n11x11, Z 0.0500`, avec
`get next material temp: 200`, aucun `macro_box_extrude_err`, le `T0` du
fichier n'a pas déclenché de changement d'outil, et le travail est allé jusqu'à
`Done printing file`. Les deux correctifs du 9 septembre sont donc prouvés en
impression, plus seulement à froid.
