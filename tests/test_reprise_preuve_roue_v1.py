"""reprise-preuve-roue-v1 (ADR-091, document 124): the relay of 20 December 2026.

The nozzle was blocked, the CFS buffer read "middle" seven times, and the
resume called the purge good and printed with nothing coming out. Every start,
relay and resume test of sans-purge-v1 is rerun on the new module; then the
proof by the CFS measuring wheel, that night first.
Software validation only, no printer transport.
"""

import ast
import importlib
import importlib.util
import json
from pathlib import Path
import sys
from types import ModuleType

import pytest

import test_resilience_resume as prev
import test_sans_purge_v1 as sp
from test_relay_grip_v3 import BACK
from test_resilience_resume import (BY_PURGE, PAUSED_CURRENT, PUSH, REFUSED, RESUMED,
                                    assert_kept_paused, assert_plain, assert_printing,
                                    printing, relay)

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/k1-control-v1/reprise-preuve-roue-v1'
NAME = '_reprise_preuve_roue'
package = ModuleType(NAME)
package.__path__ = [str(PACKAGE)] + sp.package.__path__
sys.modules[NAME] = package
module = importlib.import_module(NAME + '.kctrl_start')
policy = importlib.import_module(NAME + '.kctrl_start_policy')


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


deploy = load(PACKAGE / 'deploy.py', 'reprise_preuve_roue_deploy')
install = load(PACKAGE / 'remote_install.py', 'reprise_preuve_roue_install')

ADAPTED = ('test_rerun_revision_and_grammar',
           'test_manifest_is_current_and_builds_on_what_is_in_service',
           # The buffer alone no longer proves anything: rewritten below.
           'test_a_full_buffer_at_first_is_not_a_missed_grip')
RERUN = {name: value for name, value in vars(sp).items()
         if name.startswith('test_') and name not in ADAPTED}
assert len(RERUN) >= 230
globals().update(RERUN)
pytest_generate_tests = sp.pytest_generate_tests

HINT = REFUSED % module.RESUME_HINTS['buffer_consumption_unconfirmed']
START_PUSH = sp.PUSH


@pytest.fixture(autouse=True)
def new_module(monkeypatch, request):
    adopt(monkeypatch, request)


def adopt(monkeypatch, request):
    monkeypatch.setattr(sp, 'module', module)
    monkeypatch.setattr(sp, 'policy', policy)
    sp.adopt(monkeypatch, request)


def blocked(m):
    """The nozzle takes nothing, the buffer still reads "middle"."""
    m.buffer = 0
    m.turns = lambda: False


def test_the_night_of_20_december_stays_paused(tmp_path):
    m = printing(tmp_path)
    blocked(m)
    m.runout()
    assert m.console == [BY_PURGE % 'T1B', HINT] and 'recouper le bout' in HINT
    assert_kept_paused(m)
    assert m.count('stock_resume') == 0 and RESUMED % 'T1B' not in m.console
    assert m.tmc() == (PAUSED_CURRENT, PAUSED_CURRENT)
    assert m.commands().count(BACK) == 2 and m.commands().count(PUSH) == 13
    assert m.owner.get_status()['wheel'] == {'slot': 'T1B', 'pushed': 140., 'fed': 0.}
    # Pressed again without touching the filament: still not printing.
    with pytest.raises(RuntimeError) as error:
        m.press_resume()
    assert str(error.value) == HINT and m.count('stock_resume') == 0
    assert_kept_paused(m)
    # The tip cut again: the same button now really resumes.
    del m.turns
    m.press_resume()
    m.work()
    assert m.count('stock_T') == 1
    assert_printing(m, 'T1B')
    assert m.owner.get_status()['wheel'] == {'slot': 'T1B', 'pushed': 140., 'fed': 140.}


def test_the_module_of_that_night_did_resume_blind(tmp_path, monkeypatch, request):
    """The same blocked nozzle on sans-purge-v1: the fault is reproduced."""
    monkeypatch.setattr(sp, 'module', importlib.import_module(sp.NAME + '.kctrl_start'))
    sp.adopt(monkeypatch, request)
    m = printing(tmp_path)
    assert m.owner.get_status()['revision'] == 'sans-purge-v1'
    blocked(m)
    m.runout()
    m.work()
    assert m.paused() is False and RESUMED % 'T1B' in m.console


def feeding(m, lengths):
    """Each 20 mm push moves the wheel by the next length, then by 20 mm."""
    left = list(lengths)
    m.turns = lambda: False

    def callback(line):
        if line in (PUSH, START_PUSH):
            m.wheel -= left.pop(0) if left else 20.
    m.callback = callback


@pytest.mark.parametrize('lengths, pushes, backs', [
    ([25.] + [0.] * 5, 13, 1),              # one burst, then nothing: taken the second time
    ([0., 0., 25., 0., 25., 25., 25.], 7, 0),   # a full buffer gives the first 40 mm
    ([0., 0., 20., 0., 0., 20., 0.], 10, 0),    # 40 mm of 140: three more pushes settle it
])
def test_bursts_and_a_full_buffer_are_told_from_a_blockage(tmp_path, lengths, pushes, backs):
    m = printing(tmp_path)
    feeding(m, lengths)
    m.runout()
    m.work()
    assert_printing(m, 'T1B')
    assert m.commands().count(PUSH) == pushes and m.commands().count(BACK) == backs


def test_a_crawl_is_not_enough_and_ends(tmp_path):
    """A third of the filament, like a half-blocked nozzle: bounded, then refused."""
    m = printing(tmp_path)
    feeding(m, [7.] * 100)
    m.runout()
    assert m.console[-1] == HINT
    assert_kept_paused(m)
    assert m.commands().count(PUSH) <= 3 * 2 + 7 + module.WHEEL_EXTRA


def test_a_start_on_a_blocked_nozzle_stops_instead_of_printing(tmp_path):
    m = sp.base.Machine(tmp_path)
    m.referenced()
    blocked(m)
    with pytest.raises(RuntimeError, match='buffer_consumption_unconfirmed'):
        m.finish()
    assert m.commands().count(START_PUSH) == 7 and not m.commits()
    assert m.data['extruder']['target'] == m.data['heater_bed']['target'] == 0


@pytest.mark.parametrize('change, reason, pushes', [
    (lambda m: setattr(m.action, 'communication_measuring_wheel', lambda *a: False),
     'wheel_ack_missing', 0),
    (lambda m: setattr(m.action, 'communication_measuring_wheel', lambda *a: True),
     'wheel_unknown', 0),
    (lambda m: setattr(m, 'wheel', 'None'), 'wheel_unknown', 0),
])
def test_an_unreadable_wheel_never_resumes(tmp_path, change, reason, pushes):
    m = printing(tmp_path)
    change(m)
    m.runout()
    assert_kept_paused(m)
    assert relay(m)['last']['reason'] == reason
    assert m.commands().count(PUSH) == pushes and m.count('stock_resume') == 0


def test_a_wheel_that_restarts_from_zero_proves_nothing(tmp_path):
    """The CFS restarted in the middle of the purge: -1000 becomes 0."""
    m = printing(tmp_path)
    m.turns = lambda: False
    pushes = []

    def callback(line):
        if line == PUSH:
            pushes.append(line)
            if len(pushes) == 5:
                m.wheel = 0.
    m.callback = callback
    m.runout()
    assert_kept_paused(m)
    assert relay(m)['last']['reason'] == 'buffer_consumption_unconfirmed'


def test_rerun_revision_and_grammar(tmp_path):
    assert prev.module is module and sp.base.module is module
    m = printing(tmp_path)
    assert m.owner.get_status()['revision'] == 'reprise-preuve-roue-v1'
    assert m.owner.get_status()['wheel'] is None
    assert_plain(list(module.RESUME_HINTS.values()))
    for name in ('kctrl_start.py', 'remote_install.py'):
        ast.parse((PACKAGE / name).read_text(encoding='utf-8'), feature_version=(3, 8))


# ---------------------------------------------------------------------------
# The installer
# ---------------------------------------------------------------------------

def test_manifest_is_current_and_builds_on_what_is_in_service():
    saved = json.loads((PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
    assert saved == deploy.manifest()
    service = json.loads((sp.PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
    old = {entry['name']: entry['sha256'] for entry in service['files']}
    assert [entry['name'] for entry in saved['files']] == ['kctrl_start.py']
    assert saved['files'][0]['before_sha256'] == old['kctrl_start.py']
    for name in ('kctrl_z_keep.py', 'kctrl_filament_keep.py'):
        assert saved['protected'][deploy.EXTRAS + name] == old[name]
    for path, value in service['protected'].items():
        assert saved['protected'][path] == value


def running(**changes):
    state = {'kctrl_start': {'revision': 'reprise-preuve-roue-v1', 'enabled': True,
                             'relay': {'installed': True}},
             'kctrl_purge_guard': {'front_revision': 'bin-front-guard-v1'},
             'kctrl_end': {'revision': 'garder-le-filament-v1', 'enabled': True},
             'kctrl_z_keep': {'revision': 'sans-purge-v1', 'installed': True, 'state': 'off'},
             'kctrl_filament_keep': {'revision': 'sans-purge-v1', 'installed': True,
                                     'state': 'off', 'no_purge': False}}
    for name, values in changes.items():
        state[name] = dict(state[name], **values)
    return state


def test_the_installer_proves_the_new_start_among_the_old_neighbours():
    install.running_new(running())
    for changes in ({'kctrl_start': {'revision': 'sans-purge-v1'}},
                    {'kctrl_start': {'relay': {'installed': False}}},
                    {'kctrl_z_keep': {'revision': 'reprise-preuve-roue-v1'}},
                    {'kctrl_filament_keep': {'installed': False}}):
        with pytest.raises(RuntimeError):
            install.running_new(running(**changes))


def test_the_installer_refuses_to_lose_a_kept_z():
    install.keeps_no_z(running())
    with pytest.raises(RuntimeError, match='z_kept_would_be_lost'):
        install.keeps_no_z(running(kctrl_z_keep={'state': 'armed'}))
