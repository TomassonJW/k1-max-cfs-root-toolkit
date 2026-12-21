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


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sha256_of_package(package, name):
    return sha(PARENT / package / name)


def source(name):
    return (PACKAGE if name.endswith('.py') else PAGES) / name


MANIFEST = PACKAGE / 'manifest.json'
HOST = 'k1max-root'
EXTRAS = '/usr/share/klipper/klippy/extras/'
CONFIG = '/usr/data/printer_data/config/'
MACRO = 'k1-control-owned-start-print-v2.cfg'
PAGES = PARENT / 'spool-choice-gate-v1' / 'www' / 'bobines'
# What each file replaces: the module of 19 December 2026, the Mainsail window
# of 2 November 2026, and nothing for the new page.
BEFORE = {'kctrl_filament_keep.py': sha256_of_package('sans-purge-v1', 'kctrl_filament_keep.py'),
          'overlay.js': '209589d7961d6badd74a25ec08748e3dd0e916e19b82be8f02d6004b741cacec',
          'misc-order.js': None}
PROTECTED = {'kctrl_end.py': 'garder-le-filament-v1',
             'kctrl_z_keep.py': 'sans-purge-v1',
             'kctrl_start.py': 'reprise-preuve-roue-v1',
             'kctrl_start_context.py': 'retained-start-v1',
             'kctrl_start_policy.py': 'bin-front-guard-v1',
             'kctrl_purge_guard.py': 'bin-front-guard-v1',
             'kctrl_bin_motion.py': 'retained-start-v1',
             'kctrl_buttons.py': 'cfs-buttons-v1'}


def _macro_sha():
    """START_PRINT as garder-le-filament-v1 wrote it: not touched here."""
    spec = importlib.util.spec_from_file_location(
        'garder_le_filament_deploy', PARENT / 'garder-le-filament-v1' / 'deploy.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return hashlib.sha256(module.new_bytes(MACRO)).hexdigest()


def entry(name):
    return {'name': name, 'before_sha256': BEFORE[name], 'sha256': sha(source(name))}


def manifest():
    return {
        'schema': 1, 'name': PACKAGE.name, 'adr': 'ADR-092',
        'document': 'docs/125-interrupteurs-en-chaine.md',
        'files': [entry(name) for name in BEFORE],
        'protected': dict({EXTRAS + name: sha(PARENT / parent / name)
                           for name, parent in PROTECTED.items()},
                          **{CONFIG + MACRO: _macro_sha()}),
        'installer_sha256': sha(PACKAGE / 'remote_install.py')}


def request(mode):
    saved = json.loads(MANIFEST.read_text(encoding='utf-8'))
    if saved != manifest():
        raise SystemExit('manifest.json is not up to date; run: deploy.py manifest')
    body = {'mode': mode, 'manifest': saved, 'payloads': {
        name: base64.b64encode(source(name).read_bytes()).decode()
        for name in BEFORE}}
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
