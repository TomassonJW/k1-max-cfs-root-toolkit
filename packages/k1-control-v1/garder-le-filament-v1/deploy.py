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
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

PACKAGE = Path(__file__).resolve().parent
PARENT = PACKAGE.parent
MANIFEST = PACKAGE / 'manifest.json'
HOST = 'k1max-root'
EXTRAS = '/usr/share/klipper/klippy/extras/'
MACRO = 'k1-control-owned-start-print-v2.cfg'
# What each file replaces: the copies of garder-le-z-v1 and of
# cfs-unstable-slot-v9, in service since 17 December 2026. None: a new file.
BEFORE = {'kctrl_end.py': 'cfs-unstable-slot-v9', 'kctrl_z_keep.py': 'garder-le-z-v1',
          'kctrl_filament_keep.py': None, MACRO: 'garder-le-z-v1'}
# The macro file is edited in place, not copied here: it names the printer's
# address, which no new file of this public repository may hold.
EDITS = {MACRO: [
    ('  M140 S{bed}\n'
     '  M190 S{bed}\n'
     '  G4 P{c.soak_seconds|int * 1000}\n',
     '  M140 S{bed}\n'
     '  {% if kept %}\n'
     '  # Garder le Z (ADR-089, document 121): nothing touches the plate, so the\n'
     '  # bed heats while X and Y are homed and the filament loads or purges.\n'
     '  # KCTRL_BED_SOAK holds the prime line until it has held its target.\n'
     '  KCTRL_BED_SOAK_ARM TARGET={bed}\n'
     '  {% else %}\n'
     '  M190 S{bed}\n'
     '  G4 P{c.soak_seconds|int * 1000}\n'
     '  {% endif %}\n'),
    ('  _KCTRL_START_VERIFY PROFILE={profile} Z={saved_z|float} STAGE=after_cfs\n'
     '\n'
     '  _KCTRL_ASSERT_FILAMENT_ENGAGED STAGE=before_prime\n',
     '  _KCTRL_START_VERIFY PROFILE={profile} Z={saved_z|float} STAGE=after_cfs\n'
     '\n'
     '  {% if kept %}\n'
     '  # The kept Z was measured on a bed at temperature: the prime line and the\n'
     '  # first part wait until the bed has held its target for bed_soak seconds.\n'
     '  KCTRL_BED_SOAK TARGET={bed}\n'
     '  {% endif %}\n'
     '  _KCTRL_ASSERT_FILAMENT_ENGAGED STAGE=before_prime\n'),
    ('[kctrl_z_keep]\n',
     '[kctrl_z_keep]\n'
     '\n# Garder le filament (ADR-089, document 121): the "Garder le filament" switch\n'
     '# of the Mainsail Miscellaneous panel. Off at every Klipper start.\n'
     '[kctrl_filament_keep]\n')]}
PROTECTED = {'kctrl_start.py': 'garder-le-z-v1',
             'kctrl_start_context.py': 'retained-start-v1',
             'kctrl_start_policy.py': 'bin-front-guard-v1',
             'kctrl_purge_guard.py': 'bin-front-guard-v1',
             'kctrl_bin_motion.py': 'retained-start-v1',
             'kctrl_buttons.py': 'cfs-buttons-v1'}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _previous():
    spec = importlib.util.spec_from_file_location('garder_le_z_deploy',
                                                  PARENT / 'garder-le-z-v1' / 'deploy.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def old_bytes(name):
    """What the printer holds before the install, None for a new file."""
    if BEFORE[name] is None:
        return None
    if name == MACRO:
        return _previous().new_bytes(name)
    return (PARENT / BEFORE[name] / name).read_bytes()


def new_bytes(name):
    """What the printer must hold after the install."""
    if name not in EDITS:
        return (PACKAGE / name).read_bytes()
    data = old_bytes(name)
    for old, new in EDITS[name]:
        old, new = old.encode(), new.encode()
        if data.count(old) != 1:
            raise SystemExit('edit_not_unique: ' + name)
        data = data.replace(old, new)
    return data


def entry(name):
    before = old_bytes(name)
    found = {'name': name,
             'before_sha256': hashlib.sha256(before).hexdigest() if before is not None else None,
             'sha256': hashlib.sha256(new_bytes(name)).hexdigest()}
    if name in EDITS:
        found['edits'] = [list(pair) for pair in EDITS[name]]
    return found


def manifest():
    return {
        'schema': 1, 'name': PACKAGE.name, 'adr': 'ADR-089',
        'document': 'docs/121-garder-le-filament-en-tete.md',
        'files': [entry(name) for name in BEFORE],
        'protected': {EXTRAS + name: sha(PARENT / parent / name)
                      for name, parent in PROTECTED.items()},
        'installer_sha256': sha(PACKAGE / 'remote_install.py')}


def request(mode):
    saved = json.loads(MANIFEST.read_text(encoding='utf-8'))
    if saved != manifest():
        raise SystemExit('manifest.json is not up to date; run: deploy.py manifest')
    body = {'mode': mode, 'manifest': saved, 'payloads': {
        name: base64.b64encode((PACKAGE / name).read_bytes()).decode()
        for name in BEFORE if name not in EDITS}}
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
