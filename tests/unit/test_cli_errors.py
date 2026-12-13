"""cli.main(): every failure class maps to a typed error and a documented exit code (never a traceback)."""
import pytest

from aionsystem_test import cli
from aionsystem_test.magnify import MagnifyResult
from aionsystem_test.amplify import AmplifyResult


def run_main(monkeypatch, exc, capsys):
    def boom():
        raise exc
    monkeypatch.setattr(cli, "_main", boom)
    with pytest.raises(SystemExit) as e:
        cli.main()
    return e.value.code, capsys.readouterr()


@pytest.mark.parametrize("exc,code,needle", [
    (ValueError("max_packages must be >= 1"), 2, "E_USAGE"),
    (TypeError("bad type"), 2, "E_USAGE"),
    (MemoryError(), 2, "E_LIMIT_MEMORY"),
    (OSError("disk on fire"), 2, "E_IO"),
    (RuntimeError("bug"), 70, "E_INTERNAL"),
    (KeyboardInterrupt(), 130, ""),
])
def test_exception_classes_map_to_documented_exit_codes(monkeypatch, capsys, exc, code, needle):
    got, out = run_main(monkeypatch, exc, capsys)
    assert got == code
    assert needle in out.err
    assert "Traceback" not in out.err + out.out


def test_broken_pipe_is_a_quiet_success(monkeypatch, capsys):
    got, out = run_main(monkeypatch, BrokenPipeError(), capsys)
    assert got == 0 and out.err == ""


def test_error_text_is_escaped_and_single_line(monkeypatch, capsys):
    got, out = run_main(monkeypatch, ValueError("x\x1b[2J\nFAKE‮"), capsys)
    assert "\x1b" not in out.err and "\n" not in out.err.strip() and "‮" not in out.err


def test_debug_env_re_raises_internal_errors(monkeypatch):
    monkeypatch.setenv("AIONSYSTEM_DEBUG", "1")
    monkeypatch.setattr(cli, "_main", lambda: (_ for _ in ()).throw(RuntimeError("bug")))
    with pytest.raises(RuntimeError):
        cli.main()


def test_system_exit_passes_through(monkeypatch):
    monkeypatch.setattr(cli, "_main", lambda: (_ for _ in ()).throw(SystemExit(5)))
    with pytest.raises(SystemExit) as e:
        cli.main()
    assert e.value.code == 5


def mag(**kw):
    base = dict(recommended=[], fresh=[], fragile=[], stale=[], installed=[], install_failures=[],
                skipped_fragile=[], llm_error=None, parse_error=None, dry_run=True)
    return MagnifyResult(**{**base, **kw})


def amp(**kw):
    base = dict(attempts=0, best_pass_rate=0.0, threshold_reached=False, committed=False, forge_result=None,
                fsve_tensor=None, llm_errors=[], smoke_issues=[], dry_run=True)
    return AmplifyResult(**{**base, **kw})


def dispatch(monkeypatch, command, result):
    from types import SimpleNamespace
    from aionsystem_test.config import Config
    monkeypatch.setattr(cli, "magnify", lambda **k: result)
    monkeypatch.setattr(cli, "amplify", lambda **k: result)
    args = SimpleNamespace(command=command, test_dir="t", max_packages=1, dry_run=True, target_dir="s",
                           num_tests=1, threshold=None)
    return cli._dispatch(args, Config())


def test_silent_failures_are_now_loud_magnify_llm_error(monkeypatch, capsys):
    _, code = dispatch(monkeypatch, "magnify", mag(llm_error="ConnectionError: refused"))
    assert code == 1 and "LLM call failed" in capsys.readouterr().err


def test_silent_failures_are_now_loud_magnify_unparseable(monkeypatch, capsys):
    _, code = dispatch(monkeypatch, "magnify", mag(parse_error="No candidates"))
    assert code == 1 and "No usable package names" in capsys.readouterr().err


def test_rejected_names_are_reported_and_escaped(monkeypatch, capsys):
    _, code = dispatch(monkeypatch, "magnify", mag(recommended=["ok"], rejected=["--index-url=x\x1b[0m"]))
    out = capsys.readouterr().out
    assert code == 0 and "rejected" in out and "\x1b" not in out


def test_amplify_refusals_and_llm_errors_are_reported_and_fail(monkeypatch, capsys):
    _, code = dispatch(monkeypatch, "amplify", amp(smoke_issues=["generated tests refused (not executed): DENIED_CALL"],
                                                   llm_errors=["Initial generation failed: x"]))
    err = capsys.readouterr().err
    assert code == 1 and "refused" in err and "Initial generation failed" in err
