"""relay-grip-v3 installer on a fake disk and a fake Klipper; no printer."""

import ast
import copy
import importlib.util
import json
from pathlib import Path

import pytest

PACKAGE = (Path(__file__).resolve().parents[1]
           / 'packages/k1-control-v1/relay-grip-v3')
MACRO, GUARD = 'k1-control-owned-start-print-v2.cfg', 'bin-front-guard-v1'


def load(name):
    spec = importlib.util.spec_from_file_location('relay_grip_' + name, PACKAGE / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


deploy = load('deploy')
REST = {
    'webhooks': {'state': 'ready'}, 'print_stats': {'state': 'complete'},
    'virtual_sdcard': {'is_active': False}, 'pause_resume': {'is_paused': False},
    'extruder': {'target': 0.}, 'heater_bed': {'target': 0.},
    'toolhead': {'print_time': 10., 'estimated_print_time': 10.},
    'kctrl_end': {'pending': False},
    'kctrl_start': {'installed': True, 'phase': 'complete', 'revision': GUARD,
                    'relay': {'installed': True}, 'head': {'slot': 'T1C'}},
    'kctrl_purge_guard': {'installed': True, 'cold_installed': True, 'bin_latched': False,
                          'front_revision': GUARD}}


class Machine:
    def __init__(self, tmp_path, monkeypatch):
        self.m = load('remote_install')
        self.extras, self.backup = tmp_path / 'extras', tmp_path / 'backups' / self.m.NAME
        self.config = tmp_path / 'config'
        self.config.mkdir()
        (self.extras / '__pycache__').mkdir(parents=True)
        self.services, self.status, self.broken = [], copy.deepcopy(REST), False
        self.manifest = deploy.manifest()
        self.manifest['protected'] = {
            str(self.extras / Path(path).name): value
            for path, value in self.manifest['protected'].items()}
        for name, parent in list(deploy.BEFORE.items()) + list(deploy.PROTECTED.items()):
            self.path(name).write_bytes((deploy.PARENT / parent / name).read_bytes())
        (self.extras / '__pycache__/kctrl_start.cpython-38.pyc').write_bytes(b'old')
        for key, value in (('EXTRAS', self.extras), ('CONFIG', self.config),
                           ('BACKUP', self.backup),
                           ('READY_SECONDS', .05), ('service', self.service),
                           ('stop', lambda: self.service('stop')), ('state', self.state),
                           ('compiles', lambda name, data: compile(data, name, 'exec'))):
            monkeypatch.setattr(self.m, key, value)
        monkeypatch.setattr(self.m.time, 'sleep', lambda seconds: None)

    def path(self, name):
        return (self.extras if name.endswith('.py') else self.config) / name

    def service(self, action):
        self.services.append(action)
        if action == 'start':
            new = self.installed()
            self.status['kctrl_start']['revision'] = self.m.NAME if new else GUARD
            self.status['kctrl_start']['relay']['installed'] = not (new and self.broken)

    def state(self):
        return copy.deepcopy(self.status)

    def same(self, key):
        return all(self.m.digest(self.path(entry['name'])) == entry[key]
                   for entry in self.manifest['files'])

    def installed(self):
        return self.same('sha256')

    def run(self, mode):
        body = json.loads(json.dumps({'mode': mode, 'manifest': self.manifest, 'payloads': {
            name: deploy.base64.b64encode((PACKAGE / name).read_bytes()).decode()
            for name in deploy.BEFORE if name not in deploy.EDITS}}))
        return self.m.run(body)


@pytest.fixture
def machine(tmp_path, monkeypatch):
    return Machine(tmp_path, monkeypatch)


def test_install_validate_and_rollback(machine):
    assert machine.run('check')['ready_to_install'] is True and machine.services == []
    answer = machine.run('install')
    assert answer['status'] == 'INSTALLED' and machine.installed()
    assert (answer['machine']['start'], answer['machine']['guard']) == ('relay-grip-v3', GUARD)
    assert sorted(path.name for path in machine.config.iterdir()) == [MACRO]
    assert machine.path(MACRO).read_bytes() == deploy.new_bytes(MACRO)
    assert machine.services == ['stop', 'start']
    assert list((machine.extras / '__pycache__').iterdir()) == []
    assert machine.run('validate')['status'] == 'VALIDATED'
    assert machine.run('rollback')['status'] == 'ROLLED_BACK'
    assert machine.same('before_sha256') and not machine.backup.exists()
    assert machine.run('install')['status'] == 'INSTALLED'


@pytest.mark.parametrize('path, value, reason', [
    (('print_stats', 'state'), 'printing', 'job_busy'),
    (('print_stats', 'state'), 'paused', 'job_busy'),
    (('pause_resume', 'is_paused'), True, 'paused'),
    (('virtual_sdcard', 'is_active'), True, 'sd_active'),
    (('extruder', 'target'), 200., 'heater_target_set'),
    (('heater_bed', 'target'), 55., 'heater_target_set'),
    (('toolhead', 'print_time'), 12., 'motion_queued'),
    (('kctrl_end', 'pending'), True, 'end_busy'),
    (('kctrl_start', 'phase'), 'material', 'start_busy'),
    (('kctrl_purge_guard', 'bin_latched'), True, 'head_in_the_bin')])
def test_never_during_a_print_a_pause_or_any_motion(machine, path, value, reason):
    machine.status[path[0]][path[1]] = value
    answer = machine.run('check')
    assert answer['ready_to_install'] is False and answer['machine'] == reason
    with pytest.raises(RuntimeError, match=reason):
        machine.run('install')
    assert machine.services == [] and machine.same('before_sha256')
    assert not machine.backup.exists()


def test_a_new_code_that_does_not_come_up_is_put_back(machine):
    machine.broken = True
    with pytest.raises(RuntimeError, match='put_back.*start_relay_not_installed'):
        machine.run('install')
    assert machine.same('before_sha256') and machine.services == ['stop', 'start'] * 2
    assert machine.status['kctrl_start']['revision'] == GUARD
    assert not machine.backup.exists()


@pytest.mark.parametrize('name, reason', [
    ('kctrl_start.py', 'target_drift'), (MACRO, 'target_drift'),
    ('kctrl_purge_guard.py', 'protected_file_drift'), ('kctrl_end.py', 'protected_file_drift')])
def test_a_file_changed_by_someone_else_stops_everything(machine, name, reason):
    machine.path(name).write_bytes(b'# other\n')
    for mode in ('check', 'install'):
        with pytest.raises(RuntimeError, match=reason):
            machine.run(mode)
    assert machine.services == []


def test_manifest_is_up_to_date_and_the_installer_is_python38():
    assert json.loads(deploy.MANIFEST.read_text(encoding='utf-8')) == deploy.manifest()
    assert deploy.request('check').startswith(b'REQUEST_B64 = ')
    ast.parse((PACKAGE / 'remote_install.py').read_text(encoding='utf-8'),
              feature_version=(3, 8))
