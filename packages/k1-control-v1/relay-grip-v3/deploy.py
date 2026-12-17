#!/usr/bin/env python3
"""Run remote_install.py on the printer in one mode.

    python deploy.py manifest                       rebuild manifest.json, offline
    python deploy.py check|install|validate|rollback

The request travels on stdin of `ssh k1max-root python3 -`: the transport
writes nothing on the printer. `check` is safe during a print; `install` and
`rollback` refuse anything but a printer at rest.
"""

import base64
import hashlib
import json
from pathlib import Path
import subprocess
import sys

PACKAGE = Path(__file__).resolve().parent
PARENT = PACKAGE.parent
MANIFEST = PACKAGE / 'manifest.json'
HOST = 'k1max-root'
EXTRAS = '/usr/share/klipper/klippy/extras/'
# What each file replaces, and the neighbours they rely on: every one is the
# copy of this repository read identical on the printer on 2026-12-16, 18:50.
BEFORE = {'kctrl_start.py': 'bin-front-guard-v1',
          'k1-control-owned-start-print-v2.cfg': 'retained-start-v1'}
# The macro file is edited in place, not copied here: it names the printer's
# address, which no new file of this public repository may hold.
EDITS = {'k1-control-owned-start-print-v2.cfg': (
    '  SET_GCODE_OFFSET_BASE Z=0.0 MOVE=0\n',
    '  # X and Y too: an offset left by an earlier job shifts the part and makes its\n'
    '  # end miss the cutter (16 December 2026, document 119).\n'
    '  SET_GCODE_OFFSET_BASE X=0.0 Y=0.0 Z=0.0 MOVE=0\n')}
PROTECTED = {'kctrl_start_context.py': 'retained-start-v1',
             'kctrl_start_policy.py': 'bin-front-guard-v1',
             'kctrl_purge_guard.py': 'bin-front-guard-v1',
             'kctrl_bin_motion.py': 'retained-start-v1',
             'kctrl_end.py': 'cfs-unstable-slot-v9'}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def new_bytes(name):
    """What the printer must hold after the install."""
    if name not in EDITS:
        return (PACKAGE / name).read_bytes()
    old, new = (text.encode() for text in EDITS[name])
    data = (PARENT / BEFORE[name] / name).read_bytes()
    if data.count(old) != 1:
        raise SystemExit('edit_not_unique: ' + name)
    return data.replace(old, new)


def entry(name, parent):
    found = {'name': name, 'before_sha256': sha(PARENT / parent / name),
             'sha256': hashlib.sha256(new_bytes(name)).hexdigest()}
    if name in EDITS:
        found['edit'] = list(EDITS[name])
    return found


def manifest():
    return {
        'schema': 1, 'name': PACKAGE.name, 'adr': 'ADR-086',
        'document': 'docs/118-relais-tete-qui-n-accroche-pas.md',
        'files': [entry(name, parent) for name, parent in BEFORE.items()],
        'protected': {EXTRAS + name: sha(PARENT / parent / name)
                      for name, parent in PROTECTED.items()},
        'installer_sha256': sha(PACKAGE / 'remote_install.py')}


def request(mode):
    saved = json.loads(MANIFEST.read_text(encoding='utf-8'))
    if saved != manifest():
        raise SystemExit('manifest.json is not up to date; run: deploy.py manifest')
    body = {'mode': mode, 'manifest': saved, 'payloads': {
        name: base64.b64encode((PACKAGE / name).read_bytes()).decode() for name in BEFORE if name not in EDITS}}
    encoded = base64.b64encode(json.dumps(body).encode()).decode()
    return ('REQUEST_B64 = %r\n' % encoded).encode() + (PACKAGE / 'remote_install.py').read_bytes()


def main(argv):
    if argv[1:] == ['manifest']:
        MANIFEST.write_bytes((json.dumps(manifest(), indent=1) + '\n').encode())
        return 0
    if len(argv) != 2 or argv[1] not in ('check', 'install', 'validate', 'rollback'):
        raise SystemExit(__doc__)
    result = subprocess.run(['ssh', HOST, 'python3 -'], input=request(argv[1]),
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=600)
    sys.stdout.write(result.stdout.decode(errors='replace'))
    sys.stderr.write(result.stderr.decode(errors='replace')[-4000:])
    return result.returncode or int(b'"REFUSED"' in result.stdout)


if __name__ == '__main__':
    sys.exit(main(sys.argv))
