# Run on the K1: ssh k1max-root 'sh -s' < this file, after the two new files
# were copied to $B/new. At rest only; nothing restarts, the page is reloaded.
# Comes after pose-prevision-bobines.sh, whose files it expects in place.
K=${K:-/usr/data/k1-control-v1}; B=$K/backups/bobines-objets-exclus-v1; W=$K/current/www/bobines; M=http://127.0.0.1:7125
set -e
[ ! -e $B/old ]
(cd $B/new && sha256sum -c) <<'SUM'
9641e55d00a4cb2e65a96981eb3b595722ea014316e7aed7e4ee1dfdc3c30cb3  forecast.js
6915c36b4136710e4bdc2799da0d9985f17beab20ef955bccc1aeadcb49dcd61  spools.js
SUM
sha256sum -c <<SUM
455617e17775efff3a5d7a39557c643af640ae8be4d05a5b38adb2a87f49c570  $W/forecast.js
e698b1496e18196036b8f95608de0d72953d9a58dc671042cc3421cc5ec5811e  $W/spools.js
SUM
Q=$(curl "$M/printer/objects/query?print_stats=state&virtual_sdcard=is_active&pause_resume=is_paused" 2>/dev/null); echo "$Q"
echo "$Q" | grep -qE '"state": "(standby|complete|cancelled)"'
echo "$Q" | grep -q '"is_active": false'
echo "$Q" | grep -q '"is_paused": false'
mkdir $B/old; cp $W/forecast.js $W/spools.js $B/old/
set +e
put() { for f in forecast.js spools.js; do cat $B/$1/$f > $W/$f || return 1; done; }
same() { for f in forecast.js spools.js; do cmp -s $B/$1/$f $W/$f || return 1; done; }
if put new && same new; then echo POSE_OK
else put old; same old && echo RETOUR_ARRIERE || echo RETOUR_INCOMPLET; fi
