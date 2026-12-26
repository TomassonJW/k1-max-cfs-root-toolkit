# Run on the K1: ssh k1max-root 'sh -s' < this file, after the five new files
# were copied to $B/new. At rest only; only K1 Control's Moonraker restarts.
B=/usr/data/k1-control-v1/backups/bobines-apprentissage-v1; R=/usr/data/k1-control-v1/current
C=$R/moonraker/moonraker/moonraker/components; W=$R/www/bobines; M=http://127.0.0.1:7125
CF="kctrl_spools.py kctrl_spools_model.py"; WF="logic.js spools-logic.js spools.js"
set -e
[ ! -e $B/old ]
(cd $B/new && sha256sum -c) <<'SUM'
edde23aafc5d1b57cb72aba42d562faeb271130f7e18cee73eeb94edbcf95cb2  kctrl_spools.py
6ed06095e364c033d907cff00ff91fe3b114b8c748b53742d900cfaa0d139b5f  kctrl_spools_model.py
248b1157a1b950cef7fed8597fbdcb2edf8cb50311559cc30b881c308ada9751  logic.js
621fd7ac40a1d0db16a0f548b7af9899d38e467e3f6a18af92697264159f2471  spools-logic.js
5cc2771caf1aa0e230c8684213f053c0f41a8ad826613406359d5d4fa60505ff  spools.js
SUM
sha256sum -c <<SUM
bf0132d41429ddd2d0aa2fd9d4cd90b5cb20685f467d0128c4e61bf2e90b8931  $C/kctrl_spools.py
8b0c13f9eb582e608408ca90efb32776740f2d254586b6e1786a7d4326e7ff46  $C/kctrl_spools_model.py
69d672c4a75cb2947adefd9ba9dc51a6740dd99ec034aa336dc90702170d3b09  $W/logic.js
5025d90fe211bf6336534c2cf18d16230005c355f0398b3674a51a88ee0495db  $W/spools-logic.js
6915c36b4136710e4bdc2799da0d9985f17beab20ef955bccc1aeadcb49dcd61  $W/spools.js
SUM
Q=$(curl "$M/printer/objects/query?print_stats=state&virtual_sdcard=is_active&pause_resume=is_paused" 2>/dev/null); echo "$Q"
echo "$Q" | grep -qE '"state": "(standby|complete|cancelled)"'
echo "$Q" | grep -q '"is_active": false'
echo "$Q" | grep -q '"is_paused": false'
mkdir $B/old; for f in $CF; do cp $C/$f $B/old/; done; for f in $WF; do cp $W/$f $B/old/; done
cp -r /usr/data/k1-control-v1/state/spools $B/old/ 2>/dev/null || true
set +e
put() { for f in $CF; do cat $B/$1/$f > $C/$f; done; for f in $WF; do cat $B/$1/$f > $W/$f; done; }
put new; /etc/init.d/S56k1_control_moonraker restart
ok() { curl "$M/machine/k1_control/spools/status" 2>/dev/null | grep -q "$1"; }
i=0; until ok '"finished_checked"' || [ $i -ge 30 ]; do i=$((i+1)); sleep 2; done
if ok '"finished_checked"'; then echo POSE_OK; curl "$M/server/info" 2>/dev/null; else echo RETOUR_ARRIERE; put old; /etc/init.d/S56k1_control_moonraker restart; fi
