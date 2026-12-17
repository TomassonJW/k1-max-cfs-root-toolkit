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
# What each file replaces: the copies of relay-grip-v3, read identical on the
# printer on 17 December 2026. None: a new file.
BEFORE = {'kctrl_start.py': 'relay-grip-v3', 'kctrl_z_keep.py': None,
          MACRO: 'relay-grip-v3'}
# The macro file is edited in place, not copied here: it names the printer's
# address, which no new file of this public repository may hold.
EDITS = {MACRO: [
    ('  {% set saved_z = printer.save_variables.variables.get("z_" ~ profile) %}\n',
     '  {% set saved_z = printer.save_variables.variables.get("z_" ~ profile) %}\n'
     '  # Garder le Z (ADR-088, document 120): when the previous job ended normally\n'
     '  # with the Mainsail switch on, its Z reference is still held by the powered\n'
     '  # motors. This start then homes X and Y only and keeps that Z, the Z offset\n'
     '  # it ended with included when it is the same profile. Read at render time;\n'
     '  # KCTRL_Z_KEEP_BEGIN and KCTRL_Z_KEEP_USE prove it again before use.\n'
     '  {% set keep = printer["kctrl_z_keep"]|default({}) %}\n'
     '  {% set kept = keep.state|default("off")|string == "armed" %}\n'
     '  {% set kept_z = keep.kept or {} %}\n'
     '  {% if kept and kept_z.get("profile", "")|string == profile %}\n'
     '    {% set saved_z = kept_z.get("z")|float %}\n'
     '  {% endif %}\n'),
    ('  KCTRL_START_PLAN SLOT={tool} INDEX={position - 1} TEMP={nozzle}\n',
     '  KCTRL_START_PLAN SLOT={tool} INDEX={position - 1} TEMP={nozzle}\n'
     '  # Before anything heats: a kept Z that is no longer sure stops here.\n'
     '  KCTRL_Z_KEEP_BEGIN PATH={"kept" if kept else "probe"}\n'),
    ('  _KCTRL_PROBE_GUARD_ON CEILING={probe_ceiling}\n'
     '  CX_ROUGH_G28 EXTRUDER_TEMP={probe_temp} BED_TEMP={bed}\n'
     '  ACCURATE_G28\n'
     '  _KCTRL_PROBE_GUARD_OFF\n',
     '  {% if kept %}\n'
     '  # Z kept from the previous job: X and Y are homed again and the plate is\n'
     '  # not touched, so the nozzle needs no cleaning (kctrl_z_keep).\n'
     '  KCTRL_Z_KEEP_USE\n'
     '  {% else %}\n'
     '  _KCTRL_PROBE_GUARD_ON CEILING={probe_ceiling}\n'
     '  CX_ROUGH_G28 EXTRUDER_TEMP={probe_temp} BED_TEMP={bed}\n'
     '  ACCURATE_G28\n'
     '  _KCTRL_PROBE_GUARD_OFF\n'
     '  {% endif %}\n'),
    ('\n[kctrl_start]\nenabled: True\n',
     '\n# Garder le Z (ADR-088, document 120): the "Garder le Z" switch of the\n'
     '# Mainsail Miscellaneous panel. Off at every Klipper start. See kctrl_z_keep.py.\n'
     '[kctrl_z_keep]\n'
     '\n[kctrl_start]\nenabled: True\n')]}
PROTECTED = {'kctrl_start_context.py': 'retained-start-v1',
             'kctrl_start_policy.py': 'bin-front-guard-v1',
             'kctrl_purge_guard.py': 'bin-front-guard-v1',
             'kctrl_bin_motion.py': 'retained-start-v1',
             'kctrl_end.py': 'cfs-unstable-slot-v9',
             'kctrl_buttons.py': 'cfs-buttons-v1'}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _relay():
    spec = importlib.util.spec_from_file_location('relay_grip_v3_deploy',
                                                  PARENT / 'relay-grip-v3' / 'deploy.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def old_bytes(name):
    """What the printer holds before the install, None for a new file."""
    if BEFORE[name] is None:
        return None
    if name == MACRO:
        return _relay().new_bytes(name)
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
        'schema': 1, 'name': PACKAGE.name, 'adr': 'ADR-088',
        'document': 'docs/120-garder-le-z-entre-deux-impressions.md',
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
