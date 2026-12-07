"""ADR-082: a false CFS runout after the file never launches the stock flush.

Replays the whole V5 suite on V6, then the 7 December 2026 answer.
"""
import importlib.util
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / 'packages/k1-control-v1/end-false-runout-v6'


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


END = load('end_false_runout_v6', PACKAGE / 'kctrl_end.py')
TMC = load('patch_tmc_uart', PACKAGE / 'patch_tmc_uart.py')
v5 = load('v5_replay_for_v6', Path(__file__).with_name('test_kctrl_end_no_stock_flush_v5.py'))
for _name in dir(v5):
    if _name.startswith('test_'):
        globals()[_name] = getattr(v5, _name)
successor = v5.successor

# Recorded at 15:49:58 on 7 December 2026, with the filament present.
FALSE = b'\xf7\x01\x07\x50\x0a\x14\x24\x00\x02\xff'


@pytest.fixture(autouse=True)
def v6(monkeypatch, successor):
    class End(END.KctrlEnd):
        def get_status(self, eventtime=None):
            # The V5 replay pins its own revision name.
            return dict(super().get_status(eventtime), revision='end-no-stock-flush-v5')
    module = SimpleNamespace(**{**vars(END), 'KctrlEnd': End})
    module.load_config = lambda config: End(config)
    for target in (v5.previous, v5.v4, v5):
        monkeypatch.setattr(target, 'END', module)


def printer(state='complete', active=False, path=None, inflight=False):
    objects = {'virtual_sdcard': SimpleNamespace(is_active=lambda: active,
                                                 get_status=lambda t: {'file_path': path}),
               'print_stats': SimpleNamespace(get_status=lambda t: {'state': state})}
    end = END.KctrlEnd.__new__(END.KctrlEnd)
    end.reactor = SimpleNamespace(monotonic=lambda: 0.)
    end.printer = SimpleNamespace(lookup_object=lambda name, d=None: objects[name])
    end.inflight, end.masked, end.flush_refused = inflight, 0, 0
    return end


@pytest.mark.parametrize('form', [bytes, bytearray, list])
def test_false_runout_is_read_as_ok_with_a_valid_crc(form):
    clean = printer().filter_answer(form(FALSE))
    assert type(clean) is form
    assert list(clean[:3]) == [0xF7, 1, 7] and clean[3] == 0
    assert list(clean[4:9]) == list(FALSE[4:9])
    assert END.crc8(list(clean)[2:-1]) == clean[-1]


def test_dict_answer_keeps_its_other_fields():
    answer = {'#msgid': 7, '#msg': FALSE, '#name': '#unknown'}
    clean = printer().filter_answer(answer)
    assert clean['#msgid'] == 7 and clean['#msg'][3] == 0 and answer['#msg'] == FALSE


@pytest.mark.parametrize('kw', [{'state': 'printing', 'active': True},
                                {'state': 'printing'},
                                {'state': 'paused', 'path': 'a.gcode'}])
def test_a_print_still_sees_its_runout(kw):
    assert printer(**kw).filter_answer(FALSE) is FALSE


@pytest.mark.parametrize('kw', [{'state': 'printing', 'active': True, 'inflight': True},
                                {'state': 'paused'}, {'state': 'standby'},
                                {'state': 'cancelled'}, {'state': 'error'}])
def test_owned_end_and_rest_are_shielded(kw):
    end = printer(**kw)
    assert end.filter_answer(FALSE)[3] == 0 and end.masked == 1


@pytest.mark.parametrize('answer', [
    None, '', 3, b'', object(), FALSE[:-1], FALSE[:-1] + b'\x00',
    b'\xf7\x01\x04\x00\x08\x02\xfe', bytes([0xF7, 1, 7, 0x30]) + FALSE[4:]])
def test_any_other_answer_is_untouched(answer):
    end = printer()
    assert end.filter_answer(answer) is answer and end.masked == 0


def test_filter_never_raises():
    end = printer()
    end.printer = None
    assert end.filter_answer(FALSE) is FALSE


@pytest.mark.parametrize('kw,calls', [({'state': 'printing', 'active': True}, 1), ({}, 0)])
def test_stock_flush_only_runs_in_a_print(kw, calls):
    end, ran = printer(**kw), []
    end.flush = ran.append
    end.cmd_flush(SimpleNamespace(respond_info=lambda m: None))
    assert len(ran) == calls and end.flush_refused == 1 - calls


def test_installation_hooks_both_halves():
    end = printer()
    bus = SimpleNamespace(kctrl_filter=None)
    end.printer = SimpleNamespace(lookup_object=lambda name, d=None: bus)
    handlers = {END.FLUSH: lambda gcmd: None}
    stock = handlers[END.FLUSH]

    def register(name, func):
        if func is None:
            return handlers.pop(name)
        handlers[name] = func
    end.gcode = SimpleNamespace(ready_gcode_handlers=handlers, register_command=register)
    end._install_shield()
    assert end.shield == 'bus+flush' and end.flush is stock
    assert handlers[END.FLUSH] == end.cmd_flush and bus.kctrl_filter == end.filter_answer


def test_serial_layer_offers_the_hook():
    source = (PACKAGE / 'serial_485.py').read_text(encoding='utf-8')
    assert 'response = self.kctrl_filter(response)' in source


def test_tmc_patch_is_exact():
    assert TMC.patch(b'x\n' + TMC.BEFORE) == b'x\n' + TMC.AFTER
    with pytest.raises(ValueError):
        TMC.patch(b'x\n' + TMC.AFTER)
