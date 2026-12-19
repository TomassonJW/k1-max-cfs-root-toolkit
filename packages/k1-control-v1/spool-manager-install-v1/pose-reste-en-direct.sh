# Run on the K1: ssh k1max-root 'sh -s' < this file, after the three new files
# were copied to $B/new. At rest only; nothing restarts, the page is reloaded.
K=${K:-/usr/data/k1-control-v1}; B=$K/backups/bobines-reste-en-direct-v1; W=$K/current/www/bobines; M=http://127.0.0.1:7125
set -e
[ ! -e $B/old ]
(cd $B/new && sha256sum -c) <<'SUM'
9f844f77b11c1efcaa8a7b80eff6c4e500f1a2760c2123a19e0030965709c361  spools.js
5025d90fe211bf6336534c2cf18d16230005c355f0398b3674a51a88ee0495db  spools-logic.js
34c3b471e94137b65bb39fe8d2b799e21a857576ff5222535e64bfcbc00cef7c  styles.css
SUM
sha256sum -c <<SUM
9809b7eab65f5eca4a691cf51f8cb8d6186cf55e9dc233fd356a3f71cc7cab20  $W/spools.js
4506ce153cee24b4a8f28cf3b7f2e3fcf831856313c7cb2b94c11630614cbbb8  $W/spools-logic.js
a2e4fbff975caf52e463e3ab9b2de6c3cc59c9edd69d88577dc8e68bc292190a  $W/styles.css
SUM
Q=$(curl "$M/printer/objects/query?print_stats=state&virtual_sdcard=is_active&pause_resume=is_paused" 2>/dev/null); echo "$Q"
echo "$Q" | grep -qE '"state": "(standby|complete|cancelled)"'
echo "$Q" | grep -q '"is_active": false'
echo "$Q" | grep -q '"is_paused": false'
mkdir $B/old; cp $W/spools.js $W/spools-logic.js $W/styles.css $B/old/
set +e
# The logic first: the old window works with it, the new window needs it.
put() { for f in spools-logic.js styles.css spools.js; do cat $B/$1/$f > $W/$f || return 1; done; }
same() { for f in spools-logic.js styles.css spools.js; do cmp -s $B/$1/$f $W/$f || return 1; done; }
if put new && same new; then echo POSE_OK; else put old; same old && echo RETOUR_ARRIERE || echo RETOUR_INCOMPLET; fi
