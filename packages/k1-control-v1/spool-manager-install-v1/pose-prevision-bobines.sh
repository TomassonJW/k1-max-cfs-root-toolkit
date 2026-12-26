# Run on the K1: ssh k1max-root 'sh -s' < this file, after the five new files
# were copied to $B/new. At rest only; nothing restarts, the page is reloaded.
K=${K:-/usr/data/k1-control-v1}; B=$K/backups/bobines-prevision-v1; W=$K/current/www/bobines; M=http://127.0.0.1:7125
set -e
[ ! -e $B/old ]
[ ! -e $W/forecast.js ]
(cd $B/new && sha256sum -c) <<'SUM'
69d672c4a75cb2947adefd9ba9dc51a6740dd99ec034aa336dc90702170d3b09  logic.js
455617e17775efff3a5d7a39557c643af640ae8be4d05a5b38adb2a87f49c570  forecast.js
030a8e67eb377f2c4ea483ba8f636d1df1f6de88200cbde37eea17aff5ae07d2  styles.css
5a74eb75b92ef8ca1eda1d8e5e2ca501def21c20744998f2477dde515126a564  bobines.js
e698b1496e18196036b8f95608de0d72953d9a58dc671042cc3421cc5ec5811e  spools.js
SUM
sha256sum -c <<SUM
b3000196a02eb71fa3b9f629c52c151b154bad0319c9f5d7eb7c4d9c74a46c27  $W/logic.js
34c3b471e94137b65bb39fe8d2b799e21a857576ff5222535e64bfcbc00cef7c  $W/styles.css
da677a5a3ee5411ebe5ac63ed1089bd5de0e3a6af491e6ff95c17e2166b54d2b  $W/bobines.js
9f844f77b11c1efcaa8a7b80eff6c4e500f1a2760c2123a19e0030965709c361  $W/spools.js
5025d90fe211bf6336534c2cf18d16230005c355f0398b3674a51a88ee0495db  $W/spools-logic.js
SUM
Q=$(curl "$M/printer/objects/query?print_stats=state&virtual_sdcard=is_active&pause_resume=is_paused" 2>/dev/null); echo "$Q"
echo "$Q" | grep -qE '"state": "(standby|complete|cancelled)"'
echo "$Q" | grep -q '"is_active": false'
echo "$Q" | grep -q '"is_paused": false'
mkdir $B/old; cp $W/logic.js $W/styles.css $W/bobines.js $W/spools.js $B/old/
set +e
# What the windows import goes first; forecast.js is new, 644 or the gateway answers 403.
put() { for f in logic.js styles.css bobines.js spools.js; do cat $B/$1/$f > $W/$f || return 1; done; }
same() { for f in logic.js styles.css bobines.js spools.js; do cmp -s $B/$1/$f $W/$f || return 1; done; }
new() { cat $B/new/forecast.js > $W/forecast.js && chmod 644 $W/forecast.js && cmp -s $B/new/forecast.js $W/forecast.js; }
if new && put new && same new; then echo POSE_OK
else put old; rm -f $W/forecast.js; same old && [ ! -e $W/forecast.js ] && echo RETOUR_ARRIERE || echo RETOUR_INCOMPLET; fi
