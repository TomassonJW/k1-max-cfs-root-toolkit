"""interrupteurs-en-chaine-v1 (ADR-092, document 125): one press is enough.

Sans purge switches on Garder le filament and Garder le Z; Garder le filament
switches on Garder le Z; off goes the other way, as before. Every test of
reprise-preuve-roue-v1, and through it of every earlier start and switch, is
rerun on the new switches. Software validation only, no printer transport.
"""

import ast
import importlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
from types import ModuleType

import pytest

import test_bobines_page_v1 as pages
import test_reprise_preuve_roue_v1 as wheel
import test_sans_purge_v1 as sp
from test_sans_purge_v1 import Panel

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/k1-control-v1/interrupteurs-en-chaine-v1'
NAME = '_interrupteurs_en_chaine'
package = ModuleType(NAME)
package.__path__ = [str(PACKAGE)] + wheel.package.__path__
sys.modules[NAME] = package
FILAMENT = importlib.import_module(NAME + '.kctrl_filament_keep')
deploy = wheel.load(PACKAGE / 'deploy.py', 'interrupteurs_en_chaine_deploy')
install = wheel.load(PACKAGE / 'remote_install.py', 'interrupteurs_en_chaine_install')

ADAPTED = ('test_rerun_revision_and_grammar',
           'test_manifest_is_current_and_builds_on_what_is_in_service',
           'test_the_installer_proves_the_new_start_among_the_old_neighbours',
           'test_the_installer_refuses_to_lose_a_kept_z',
           # The refusals ADR-092 replaces.
           'test_keeping_the_filament_needs_garder_le_z',
           'test_no_purge_needs_the_filament_kept')
RERUN = {name: value for name, value in vars(wheel).items()
         if name.startswith('test_') and name not in ADAPTED}
assert len(RERUN) >= 230
globals().update(RERUN)
pytest_generate_tests = wheel.pytest_generate_tests


@pytest.fixture(autouse=True)
def new_module(monkeypatch, request):
    monkeypatch.setattr(sp, 'FILAMENT', FILAMENT)
    wheel.adopt(monkeypatch, request)


def test_sans_purge_alone_switches_the_three_on():
    p = Panel()
    p.pin('sans_purge', 1)
    assert p.shown() == (1., 1., 1.)
    assert p.keep.state == 'waiting' and p.filament.wanted() and p.filament.no_purge is True
    # The screen says what came along, and that the next print still probes.
    for words in ('Sans purge active', 'Garder le filament active aussi',
                  'Garder le Z active aussi', 'palpe encore'):
        assert words in p.display()
    p.now += 5.
    assert p.shown() == (1., 1., 1.)


def test_garder_le_filament_switches_garder_le_z_on_and_not_sans_purge():
    p = Panel()
    p.pin('garder_le_filament', 1)
    assert p.shown() == (1., 1., 0.) and 'Garder le Z active aussi' in p.display()
    p.pin('sans_purge', 1)
    assert p.shown() == (1., 1., 1.) and 'aussi' not in p.display()


def test_garder_le_z_alone_stays_alone():
    p = Panel()
    p.pin('garder_le_z', 1)
    assert p.shown() == (1., 0., 0.)
    p.pin('sans_purge', 1)
    assert p.shown() == (1., 1., 1.) and 'Garder le Z active aussi' not in p.display()


@pytest.mark.parametrize('name, left', [
    ('garder_le_z', (0., 0., 0.)), ('garder_le_filament', (1., 0., 0.)),
    ('sans_purge', (1., 1., 0.))])
def test_off_goes_the_other_way(name, left):
    p = Panel()
    p.pin('sans_purge', 1)
    p.pin(name, 0)
    assert p.shown() == left
    p.pin('sans_purge', 1)
    assert p.shown() == (1., 1., 1.)


def test_a_kept_z_is_not_lost_by_a_switch_pressed_after_it():
    p = Panel()
    p.pin('sans_purge', 1)
    p.kept_end()
    assert p.keep.state == 'armed'
    kept = dict(p.keep.kept)
    p.pin('garder_le_filament', 0)
    p.pin('sans_purge', 1)
    assert p.keep.state == 'armed' and p.keep.kept == kept


def test_pressed_during_a_print_the_three_wait_for_its_end():
    p = Panel()
    p.print_job()
    p.pin('sans_purge', 1)
    assert p.shown() == (1., 1., 1.) and p.keep.seen_job is True
    assert 'palpe encore' not in p.display()


@pytest.mark.parametrize('name', ['garder_le_filament', 'sans_purge'])
def test_without_garder_le_z_they_are_refused_and_fall_back(name):
    p = Panel()
    del p.objects['kctrl_z_keep']
    p.pin(name, 1)
    assert not p.filament.wanted() and p.filament.no_purge is False
    assert 'Garder le Z ne s allume pas' in p.display()
    p.now += 1.5
    assert p.shown()[1:] == (0., 0.)


def test_the_messages_stay_plain():
    p = Panel()
    p.pin('sans_purge', 1)
    p.said.append(p.display())
    for text in p.said:
        assert text.isascii() and "'" not in text and not text.startswith('!!'), text


def test_rerun_revision_and_grammar():
    assert Panel().filament.get_status(0.)['revision'] == 'interrupteurs-en-chaine-v1'
    for name in ('kctrl_filament_keep.py', 'remote_install.py'):
        ast.parse((PACKAGE / name).read_text(encoding='utf-8'), feature_version=(3, 8))


# ---------------------------------------------------------------------------
# The order in Mainsail
# ---------------------------------------------------------------------------

@pytest.mark.skipif(shutil.which('node') is None, reason='node absent')
def test_the_order_passes_under_node():
    pages.run_node_tests('misc-order.test.mjs')


def test_the_window_loads_the_order_apart():
    overlay = (deploy.PAGES / 'overlay.js').read_text(encoding='utf-8')
    assert 'import("./misc-order.js")' in overlay and 'from "./misc-order.js"' not in overlay


# ---------------------------------------------------------------------------
# The installer
# ---------------------------------------------------------------------------

def test_manifest_is_current_and_builds_on_what_is_in_service():
    saved = json.loads((PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
    assert saved == deploy.manifest()
    before = json.loads((sp.PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
    start = json.loads((wheel.PACKAGE / 'manifest.json').read_text(encoding='utf-8'))
    old = {entry['name']: entry['sha256'] for entry in before['files'] + start['files']}
    files = {entry['name']: entry['before_sha256'] for entry in saved['files']}
    assert files['kctrl_filament_keep.py'] == old['kctrl_filament_keep.py']
    assert files['misc-order.js'] is None and set(files) == {
        'kctrl_filament_keep.py', 'overlay.js', 'misc-order.js'}
    for name in ('kctrl_start.py', 'kctrl_z_keep.py'):
        assert saved['protected'][deploy.EXTRAS + name] == old[name]


def test_each_file_goes_where_it_is_served():
    assert install.target('kctrl_filament_keep.py').parent == install.EXTRAS
    for name in ('overlay.js', 'misc-order.js'):
        assert install.target(name).as_posix() == \
            '/usr/data/k1-control-v1/current/www/bobines/' + name


def running(**changes):
    return wheel.running(**dict(
        {'kctrl_filament_keep': {'revision': 'interrupteurs-en-chaine-v1'}}, **changes))


def test_the_installer_proves_the_new_switches_and_keeps_a_kept_z():
    install.running_new(running())
    install.keeps_no_z(running())
    with pytest.raises(RuntimeError):
        install.running_new(wheel.running())
    with pytest.raises(RuntimeError):
        install.running_new(running(kctrl_start={'revision': 'sans-purge-v1'}))
    with pytest.raises(RuntimeError, match='z_kept_would_be_lost'):
        install.keeps_no_z(running(kctrl_z_keep={'state': 'armed'}))
