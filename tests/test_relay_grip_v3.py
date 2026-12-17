"""relay-grip-v3 (ADR-086, document 118): the relay of 16 December 2026.

Every test of bin-front-guard-v1, the accident in front of the bin and all the
relays and resumes before it included, is rerun on the new module, then
the three things that night showed: a tip the gears do not take, a print back
5 C under its file, and a screen retry that loaded again from scratch.
Software validation only, no printer transport.
"""

import ast
import importlib
import importlib.util
from pathlib import Path
import sys
from types import ModuleType

import pytest

import test_resilience_resume as prev
import test_bin_front_guard_v1 as front
from test_resilience_resume import (BY_PURGE, PARAM, PAUSED_CURRENT, PUSH, REFUSED,
                                    assert_kept_paused, assert_plain, assert_printing,
                                    printing, relay)

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/k1-control-v1/relay-grip-v3'
MACRO = 'k1-control-owned-start-print-v2.cfg'
NAME = '_relay_grip'
package = ModuleType(NAME)
package.__path__ = [str(PACKAGE)] + front.package.__path__
sys.modules[NAME] = package
module = importlib.import_module(NAME + '.kctrl_start')
policy = importlib.import_module(NAME + '.kctrl_start_policy')
guard = importlib.import_module(NAME + '.kctrl_purge_guard')

ADAPTED = ('test_purge_that_proves_nothing_keeps_the_pause_until_resume_succeeds',
           'test_rerun_revision_and_grammar')
RERUN = {name: value for name, value in vars(front).items()
         if name.startswith('test_') and name not in ADAPTED}
globals().update(RERUN)
pytest_generate_tests = prev.pytest_generate_tests

BACK = 'G1 E-8.000 F300'
RETRY = 'BOX_TNN_RETRY_PROCESS'


@pytest.fixture(autouse=True)
def new_module(monkeypatch, request):
    monkeypatch.setattr(front, 'module', module)
    monkeypatch.setattr(front, 'policy', policy)
    monkeypatch.setattr(front, 'PACKAGE', PACKAGE)
    monkeypatch.setattr(front, 'Guard', guard.KctrlPurgeGuard)
    front.adopt(monkeypatch, request)


def full_until(m, back):
    """The buffer stays full until the tip was presented `back` times."""
    m.buffer = 1
    seen = []

    def callback(line):
        if line == BACK:
            seen.append(line)
            if len(seen) == back:
                m.buffer = 0
    m.callback = callback


@pytest.mark.parametrize('back', [1, 2])
def test_a_tip_the_gears_miss_is_presented_again_hotter(tmp_path, back):
    m = printing(tmp_path)
    full_until(m, back)
    m.runout()
    m.work()
    assert_printing(m, 'T1B')
    sent = m.commands()
    assert sent.count(BACK) == back and sent.count(PUSH) == 3 * back + 7
    first = sent.index(BACK)
    assert sent[:first].count(PUSH) == 3 and 'M109 S220.000' in sent[:first]
    # Back at the print temperature before the head leaves the bin.
    last = len(sent) - 1 - sent[::-1].index(PUSH)
    assert 'M109 S200.000' in sent[last:sent.index('G1 Y273 F15000', last)]


def test_a_tip_never_taken_keeps_the_pause_and_says_what_to_do(tmp_path):
    m = printing(tmp_path)
    m.buffer = 1
    m.runout()
    sentence = REFUSED % module.RESUME_HINTS['buffer_consumption_unconfirmed']
    assert m.console == [BY_PURGE % 'T1B', sentence] and 'recouper le bout' in sentence
    assert_kept_paused(m)
    assert m.commands().count(BACK) == 2 and m.commands().count(PUSH) == 13
    assert m.count('stock_resume') == 0 and m.tmc() == (PAUSED_CURRENT, PAUSED_CURRENT)
    assert m.data['extruder']['target'] == 195.      # what the pause held
    m.buffer = 0                                     # the tip was cut again
    m.press_resume()
    m.work()
    assert m.count('stock_T') == 1
    assert_printing(m, 'T1B')


def test_the_usual_purge_is_unchanged(tmp_path):
    m = printing(tmp_path)
    m.runout()
    m.work()
    assert_printing(m, 'T1B')
    assert m.commands().count(PUSH) == 7 and BACK not in m.commands()
    assert 'M109 S220.000' not in m.commands()


def test_a_full_buffer_at_first_is_not_a_missed_grip(tmp_path):
    m = printing(tmp_path)
    m.buffer = 1
    pushes = []

    def callback(line):
        if line == PUSH:
            pushes.append(line)
            m.buffer = 1 if len(pushes) < 3 else 0
    m.callback = callback
    m.runout()
    m.work()
    assert_printing(m, 'T1B')
    assert len(pushes) == 7 and BACK not in m.commands()


def test_head_emptied_by_the_pull_back_stops_there(tmp_path):
    m = printing(tmp_path)
    m.buffer = 1
    prev.once(m, BACK, lambda: m.data[prev.HEAD].update(filament_detected=False))
    m.runout()
    assert m.commands().count(PUSH) == 3 and m.paused() is True
    assert relay(m)['last']['reason'] == 'retained_filament_changed'


def test_the_print_comes_back_at_the_temperature_it_had(tmp_path):
    """The stock pause record said 195, the file was at 200."""
    m = printing(tmp_path)
    m.refill_mode = 'nothing'
    m.pause_print()
    m.unit('T1C')['mode'] = '0'
    m.data[PARAM]['hotend_temp'] = 195
    m.press_resume()
    m.work()
    assert_printing(m, 'T1C')                        # asserts a 200 C target


def test_temperature_of_another_file_is_not_used(tmp_path):
    m = printing(tmp_path)
    m.pause_print()
    m.owner.printing.update(filename='other.gcode', nozzle=250.)
    assert m.owner._resume_temp() == 200.
    m.owner.printing.update(filename='job.gcode', nozzle=0.)
    assert m.owner._resume_temp() == 200.
    m.owner.printing = None
    assert m.owner._resume_temp() == 200.


def with_retry(tmp_path, monkeypatch):
    calls, hook = [], prev.hook

    def install(m):
        m.ready_gcode_handlers.setdefault(RETRY, lambda gcmd: calls.append('stock'))
        hook(m)
    monkeypatch.setattr(prev, 'hook', install)
    m = printing(tmp_path)
    assert m.ready_gcode_handlers[RETRY] == m.owner._retry
    return m, calls


def test_screen_retry_with_the_filament_at_the_head_resumes_by_purge(tmp_path, monkeypatch):
    m, calls = with_retry(tmp_path, monkeypatch)
    m.buffer = 1
    m.runout()
    assert m.paused() is True
    m.buffer = 0
    m.ready_gcode_handlers[RETRY](m.gcmd())
    m.work()
    assert calls == [] and m.count('stock_T') == 1
    assert_printing(m, 'T1B')


def test_screen_retry_is_left_alone_otherwise(tmp_path, monkeypatch):
    m, calls = with_retry(tmp_path, monkeypatch)
    m.ready_gcode_handlers[RETRY](m.gcmd())           # running print
    assert calls == ['stock']
    m.load_mode = 'empty'
    m.runout()                                        # nothing at the head
    m.ready_gcode_handlers[RETRY](m.gcmd())
    assert calls == ['stock'] * 2 and m.commands().count(PUSH) == 0


def test_a_retry_at_the_bin_park_after_a_failed_relay_is_safe(tmp_path, monkeypatch):
    """Both nights at once: the tip not taken, the head parked before the bin."""
    m, calls = with_retry(tmp_path, monkeypatch)
    m.buffer = 1
    m.runout()
    m.work()
    assert m.paused() is True
    front.accident(m)
    m.buffer = 0
    m.ready_gcode_handlers[RETRY](m.gcmd())
    m.work()
    assert calls == [] and m.paused() is False and m.refusals == 0
    assert m.commands().count(PUSH) == 7
    assert min(front.heights(m)) >= 30.
    assert tuple(m.position[:3]) == (210., 273., 35.05)
    m.stock_move(z=front.LAYER)                       # what the file does next
    assert m.refusals == 0 and ('cool',) not in m.events


def test_a_retry_that_needs_a_real_load_stays_stock_and_its_resume_safe(tmp_path, monkeypatch):
    """16 December, 12:15: the stock loads again, then calls RESUME itself."""
    m, calls = with_retry(tmp_path, monkeypatch)
    front.accident(m)
    m.owner.resume_hooks[RETRY] = lambda gcmd: (
        calls.append('stock'), m.run_script_from_command('RESUME'))
    m.ready_gcode_handlers[RETRY](m.gcmd())
    m.work()
    assert calls == ['stock'] and m.paused() is False and m.refusals == 0
    assert min(front.heights(m)) >= 30.
    assert tuple(m.position[:3]) == (210., 273., 35.05)


def test_the_start_clears_a_forgotten_shift_before_any_homing():
    spec = importlib.util.spec_from_file_location('relay_grip_deploy_v3', PACKAGE / 'deploy.py')
    deploy = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(deploy)
    installed = ROOT / 'packages/k1-control-v1/retained-start-v1' / MACRO
    before, after = (data.decode().splitlines()
                     for data in (installed.read_bytes(), deploy.new_bytes(MACRO)))
    removed = [line for line in before if line not in after]
    added = [line for line in after if line not in before]
    assert removed == ['  SET_GCODE_OFFSET_BASE Z=0.0 MOVE=0']
    assert [line for line in added if not line.startswith('  # ')] == [
        '  SET_GCODE_OFFSET_BASE X=0.0 Y=0.0 Z=0.0 MOVE=0']
    reset = after.index('  SET_GCODE_OFFSET_BASE X=0.0 Y=0.0 Z=0.0 MOVE=0')
    assert after.index('[gcode_macro START_PRINT]') < reset
    assert reset < next(i for i, line in enumerate(after) if line.startswith('  CX_ROUGH_G28 '))
    # Nothing between them can bring a shift back.
    assert not [line for line in after[reset + 1:] if 'OFFSET_BASE X=' in line]


def test_a_firmware_without_the_retry_still_installs(tmp_path):
    m = printing(tmp_path)
    assert RETRY not in m.ready_gcode_handlers and relay(m)['installed'] is True


def test_rerun_revision_and_grammar(tmp_path):
    assert len(RERUN) >= 160 and prev.module is module and prev.base.module is module
    m = printing(tmp_path)
    assert m.owner.get_status()['revision'] == 'relay-grip-v3'
    assert_plain(list(module.RESUME_HINTS.values()))
    ast.parse((PACKAGE / 'kctrl_start.py').read_text(encoding='utf-8'), feature_version=(3, 8))
