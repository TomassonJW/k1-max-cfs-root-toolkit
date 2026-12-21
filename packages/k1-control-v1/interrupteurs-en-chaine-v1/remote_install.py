"""Put interrupteurs-en-chaine-v1 on the printer: one module, two pages, idle only.

Run on the printer by `python3 -`; deploy.py puts REQUEST_B64 in front of this
source. Modes: `check` reads and compiles, nothing written; `install` backs
the files up, writes them, restarts Klipper and proves the revisions, or puts them back;
`validate` reads; `rollback` puts them back.

No heating, no motion, no filament command. Klipper is read through its own
socket. Once it is stopped it is started again whatever happens. A Z kept by
"Garder le Z" is lost by the restart: the install refuses while one is kept.
"""

import base64
import hashlib
import json
import os
from pathlib import Path
import socket
import stat
import subprocess
import time

NAME = 'interrupteurs-en-chaine-v1'
KEEP = 'sans-purge-v1'            # Garder le Z, in service, not replaced
START = 'reprise-preuve-roue-v1'  # in service, not replaced
END = 'garder-le-filament-v1'    # in service, not replaced
GUARD = 'bin-front-guard-v1'          # in service under this package, not replaced
EXTRAS = Path('/usr/share/klipper/klippy/extras')
CONFIG = Path('/usr/data/printer_data/config')
PAGES = Path('/usr/data/k1-control-v1/current/www/bobines')
BACKUP = Path('/usr/data/k1-control-v1/backups/' + NAME)
SERVICE = '/etc/init.d/S55klipper_service'
PIDFILE = Path('/var/run/klippy.pid')
KLIPPY_PYTHON = '/usr/share/klippy-env/bin/python'
SOCKET = '/tmp/klippy_uds'
READY_SECONDS = 120
STAGE = '.kctrl-chaine-next'
QUERY = {'webhooks': ['state'], 'print_stats': ['state'], 'virtual_sdcard': ['is_active'],
         'pause_resume': ['is_paused'], 'extruder': ['target'], 'heater_bed': ['target'],
         'toolhead': ['print_time', 'estimated_print_time'], 'kctrl_end': None,
         'kctrl_start': None, 'kctrl_purge_guard': None, 'kctrl_z_keep': None,
         'kctrl_filament_keep': None}
IDLE_PRINT = ('standby', 'cancelled', 'complete', 'error')
START_ACTIVE = ('planned', 'referenced', 'material')


def target(name):
    return {'.py': EXTRAS, '.js': PAGES}.get(Path(name).suffix, CONFIG) / name


def digest(path):
    path = Path(path)
    if path.is_symlink():
        raise RuntimeError('unexpected_symlink_' + path.name)
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None


def state():
    conn = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    conn.settimeout(5)
    try:
        conn.connect(SOCKET)
        conn.sendall((json.dumps({'id': 1, 'method': 'objects/query',
                                  'params': {'objects': QUERY}}) + '\x03').encode())
        data = b''
        while not data.endswith(b'\x03'):
            chunk = conn.recv(65536)
            if not chunk:
                raise RuntimeError('klippy_socket_closed')
            data += chunk
    finally:
        conn.close()
    reply = json.loads(data[:-1].decode())
    if 'error' in reply:
        raise RuntimeError('klippy_error: ' + str(reply['error'])[:200])
    return reply['result']['status']


def require(condition, reason):
    if not condition:
        raise RuntimeError(reason)


def idle(s):
    """Nothing prints, pauses, heats or moves; every owner is at rest."""
    require(s['webhooks']['state'] == 'ready', 'klipper_not_ready')
    require(s['print_stats']['state'] in IDLE_PRINT, 'job_busy')
    require(s['virtual_sdcard']['is_active'] is False, 'sd_active')
    require(s['pause_resume']['is_paused'] is False, 'paused')
    for heater in ('extruder', 'heater_bed'):
        require(s[heater]['target'] == 0, 'heater_target_set')
    head = s['toolhead']
    require(head['print_time'] <= head['estimated_print_time'] + .05, 'motion_queued')
    require(s['kctrl_end'].get('pending') is False, 'end_busy')
    start = s['kctrl_start']
    require(start.get('installed') is True and start.get('phase') not in START_ACTIVE,
            'start_busy')
    guard = s['kctrl_purge_guard']
    require(guard.get('installed') is True and guard.get('cold_installed') is True,
            'guard_not_installed')
    require(guard.get('bin_latched') is False, 'head_in_the_bin')


def keeps_no_z(s):
    """A restart drops a Z kept by Garder le Z: never behind Thomas's back."""
    keep = s.get('kctrl_z_keep') or {}
    require(keep.get('state') in (None, 'off', 'waiting'), 'z_kept_would_be_lost')


def running_new(s):
    """The new code runs above the same end and bin guard, every switch off
    as after every Klipper start."""
    start, guard, end = s['kctrl_start'], s['kctrl_purge_guard'], s['kctrl_end']
    keep = s.get('kctrl_z_keep') or {}
    filament = s.get('kctrl_filament_keep') or {}
    require(start.get('revision') == START and start.get('enabled') is True, 'start_not_running')
    require((start.get('relay') or {}).get('installed') is True, 'start_relay_not_installed')
    require(guard.get('front_revision') == GUARD, 'guard_revision')
    require(end.get('revision') == END and end.get('enabled') is True, 'end_not_running')
    require(keep.get('revision') == KEEP and keep.get('installed') is True, 'keep_not_installed')
    require(filament.get('revision') == NAME and filament.get('installed') is True
            and filament.get('state') == 'off' and filament.get('no_purge') is False,
            'filament_keep_not_installed')


def summary(s):
    keep = s.get('kctrl_z_keep') or {}
    filament = s.get('kctrl_filament_keep') or {}
    return {'print': s['print_stats']['state'], 'start': s['kctrl_start'].get('revision'),
            'end': s['kctrl_end'].get('revision'),
            'guard': s['kctrl_purge_guard'].get('front_revision'),
            'head': s['kctrl_start'].get('head'),
            'keep': {key: keep.get(key) for key in ('revision', 'state', 'installed')}
            if keep else None,
            'filament': {key: filament.get(key) for key in (
                'revision', 'state', 'no_purge', 'installed')} if filament else None}


def compiles(name, data):
    """With Klipper's own interpreter, from stdin: no file written."""
    result = subprocess.run(
        [KLIPPY_PYTHON, '-c',
         'import sys; compile(sys.stdin.buffer.read(), sys.argv[1], "exec")', name],
        input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
    require(result.returncode == 0, 'does_not_compile_' + name)


def replace(path, data, mode):
    staged = Path(str(path) + STAGE)
    try:
        with staged.open('wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(str(staged), mode)
        os.replace(str(staged), str(path))
    finally:
        if staged.exists():
            staged.unlink()


def clear_bytecode(names):
    for name in names:
        for entry in (EXTRAS / '__pycache__').glob(Path(name).stem + '.*.pyc'):
            entry.unlink()


def service(action):
    result = subprocess.run([SERVICE, action], stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, timeout=30)
    require(result.returncode == 0, 'service_' + action + '_failed')


def stop():
    pid = PIDFILE.read_text().strip()
    require(pid.isdigit(), 'invalid_pid')
    service('stop')
    deadline = time.monotonic() + 15
    while Path('/proc/' + pid).exists():
        require(time.monotonic() < deadline, 'old_process_remains')
        time.sleep(.2)


def wait(check):
    deadline, last = time.monotonic() + READY_SECONDS, ''
    while time.monotonic() < deadline:
        try:
            current = state()
            idle(current)
            check(current)
            return current
        except Exception as error:
            last = str(error)
            time.sleep(1)
    raise RuntimeError('ready_not_confirmed: ' + last)


def restore(files):
    """Put the saved files back, each proven before it is written; a file that
    did not exist before is removed."""
    modes = json.loads((BACKUP / 'modes.json').read_text())
    for entry in files:
        require(digest(BACKUP / entry['name']) == entry['before_sha256'], 'backup_corrupt')
    for entry in files:
        if entry['before_sha256'] is None:
            path = target(entry['name'])
            if path.exists():
                path.unlink()
        else:
            replace(target(entry['name']), (BACKUP / entry['name']).read_bytes(),
                    modes[entry['name']])
    clear_bytecode(modes)


def swap(files, write, check):
    """Stop, write, start, prove. A failure puts the saved files back."""
    try:
        stop()
        write()
        service('start')
        return wait(check)
    except Exception as error:
        try:
            service('stop')
        except Exception:
            pass
        try:
            restore(files)
        finally:
            service('start')
        wait(lambda s: None)
        raise RuntimeError('put_back: ' + str(error))


def run(request):
    manifest, mode = request['manifest'], request['mode']
    files = manifest['files']
    names = [entry['name'] for entry in files]
    found = {entry['name']: digest(target(entry['name'])) for entry in files}
    before = all(found[entry['name']] == entry['before_sha256'] for entry in files)
    after = all(found[entry['name']] == entry['sha256'] for entry in files)
    if mode == 'validate':
        require(after, 'files_not_installed')
        current = state()
        running_new(current)
        return {'status': 'VALIDATED', 'machine': summary(current)}
    for path, value in sorted(manifest['protected'].items()):
        require(digest(path) == value, 'protected_file_drift: ' + path)
    if mode == 'rollback':
        require(after, 'rollback_foreign_file')
        for entry in files:
            require(digest(BACKUP / entry['name']) == entry['before_sha256'], 'backup_corrupt')
        idle(state())
        current = swap(files, lambda: restore(files), lambda s: None)
        BACKUP.rename('%s.rolled-back-%d' % (BACKUP, int(time.time())))
        return {'status': 'ROLLED_BACK', 'machine': summary(current)}
    require(mode in ('check', 'install'), 'unknown_mode')
    require(before, 'target_drift: ' + json.dumps(found))
    payloads = {}
    for entry in files:
        if 'edits' in entry:
            # Passages of the installed file, each unique, proven by the hash
            # of the result.
            data = target(entry['name']).read_bytes()
            for old, new in entry['edits']:
                old, new = old.encode(), new.encode()
                require(data.count(old) == 1, 'edit_not_unique')
                data = data.replace(old, new)
        else:
            data = base64.b64decode(request['payloads'][entry['name']])
        require(hashlib.sha256(data).hexdigest() == entry['sha256'], 'payload_hash')
        if entry['name'].endswith('.py'):
            compiles(entry['name'], data)
        payloads[entry['name']] = data
    if mode == 'check':
        try:
            current = state()
            idle(current)
            keeps_no_z(current)
            rest = 'idle'
        except Exception as error:
            rest = str(error)
        return {'status': 'CHECKED', 'ready_to_install': rest == 'idle', 'machine': rest}
    current = state()
    idle(current)
    keeps_no_z(current)
    require(not BACKUP.exists(), 'backup_exists')
    BACKUP.mkdir(parents=True)
    modes = {}
    for entry in files:
        name = entry['name']
        if entry['before_sha256'] is None:
            modes[name] = 0o644          # new file: nothing to save
            continue
        (BACKUP / name).write_bytes(target(name).read_bytes())
        modes[name] = stat.S_IMODE(os.stat(str(target(name))).st_mode)
    (BACKUP / 'modes.json').write_text(json.dumps(modes))

    def write():
        for name in names:
            replace(target(name), payloads[name], modes[name])
        clear_bytecode(names)
        for entry in files:
            require(digest(target(entry['name'])) == entry['sha256'], 'written_hash')
    try:
        current = state()                # again, right before the stop
        idle(current)
        keeps_no_z(current)
        current = swap(files, write, running_new)
    except Exception:
        BACKUP.rename('%s.failed-%d' % (BACKUP, int(time.time())))
        raise
    return {'status': 'INSTALLED', 'machine': summary(current)}


if __name__ == '__main__':
    try:
        answer = run(json.loads(base64.b64decode(REQUEST_B64)))  # noqa: F821
    except Exception as failure:
        answer = {'status': 'REFUSED', 'reason': str(failure)}
    print(json.dumps(answer, indent=1))
