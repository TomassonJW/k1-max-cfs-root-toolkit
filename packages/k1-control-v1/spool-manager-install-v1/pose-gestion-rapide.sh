# Run on the K1: ssh k1max-root 'sh -s' < this file, after the three new files
# were copied to $B/new. At rest only; only K1 Control's Moonraker restarts.
B=/usr/data/k1-control-v1/backups/bobines-gestion-rapide-v1; R=/usr/data/k1-control-v1/current
C=$R/moonraker/moonraker/moonraker/components; W=$R/www/bobines; M=http://127.0.0.1:7125
set -e
[ ! -e $B/old ]
(cd $B/new && sha256sum -c) <<'SUM'
8b0c13f9eb582e608408ca90efb32776740f2d254586b6e1786a7d4326e7ff46  kctrl_spools_model.py
9809b7eab65f5eca4a691cf51f8cb8d6186cf55e9dc233fd356a3f71cc7cab20  spools.js
a2e4fbff975caf52e463e3ab9b2de6c3cc59c9edd69d88577dc8e68bc292190a  styles.css
SUM
sha256sum -c <<SUM
42588732ade49a0859d8cd8e4136047aa0532ab75de0e5e51c571e626321590b  $C/kctrl_spools_model.py
60711eada60f472d2e18d8b20342d193ffcbeaae1e0c475eace77b8d1f0725cc  $W/spools.js
80c26e024e3b0c940bdd4c2651dec228d2dacda37b47271b82c4857260f2bad5  $W/styles.css
SUM
Q=$(curl "$M/printer/objects/query?print_stats=state&virtual_sdcard=is_active&pause_resume=is_paused" 2>/dev/null); echo "$Q"
echo "$Q" | grep -qE '"state": "(standby|complete|cancelled)"'
echo "$Q" | grep -q '"is_active": false'
echo "$Q" | grep -q '"is_paused": false'
mkdir $B/old; cp $C/kctrl_spools_model.py $W/spools.js $W/styles.css $B/old/
cp -r /usr/data/k1-control-v1/state/spools $B/old/ 2>/dev/null || true
set +e
put() { cat $B/$1/kctrl_spools_model.py > $C/kctrl_spools_model.py; cat $B/$1/spools.js > $W/spools.js; cat $B/$1/styles.css > $W/styles.css; }
put new; /etc/init.d/S56k1_control_moonraker restart
ok() { curl "$M/machine/k1_control/spools/status" 2>/dev/null | grep -q '"revision"'; }
i=0; until ok || [ $i -ge 30 ]; do i=$((i+1)); sleep 2; done
if ok; then echo POSE_OK; curl "$M/server/info" 2>/dev/null; else echo RETOUR_ARRIERE; put old; /etc/init.d/S56k1_control_moonraker restart; fi
