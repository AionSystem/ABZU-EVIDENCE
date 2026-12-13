import types

import pytest
from hypothesis import settings

from aionsystem_test.pde_types import PDEFinding, FindingsRegister
from aionsystem_test.forge_audit import ForgeAuditResult
from aionsystem_test.llm import LLMResult
from aionsystem_test.cal_gate import run_cal_gate
from aionsystem_test.fa_gate import run_fa_gate
from aionsystem_test.forge_audit import merge_gate_registers


@pytest.fixture
def mock_finding():
    """Factory fixture: mock_finding(severity='HIGH') -> PDEFinding."""
    from helpers import build_finding

    def _make(severity="HIGH"):
        return build_finding(
            finding="Test finding for unit tests",
            severity=severity,
            domain="FLAWS",
            region="test_region",
            finding_confidence=0.85,
        )
    return _make


@pytest.fixture
def mock_register():
    """Factory fixture: mock_register(findings=None) -> FindingsRegister."""
    from helpers import build_register

    def _make(findings=None):
        return build_register(findings=tuple(findings or ()))
    return _make


@pytest.fixture
def mock_forge_result():
    """Factory fixture: mock_forge_result() -> ForgeAuditResult from two clean registers."""
    from helpers import build_register

    def _make(skip_compliance=False):
        return merge_gate_registers(build_register(), build_register(), skip_compliance=skip_compliance)
    return _make


@pytest.fixture
def mock_llm_result():
    """Factory fixture: mock_llm_result(success=True) -> LLMResult."""
    def _make(success=True):
        if success:
            return LLMResult(success=True, text="Generated test content")
        return LLMResult(success=False, text=None, error="LLM call failed")
    return _make


# Register hypothesis profiles
settings.register_profile('ci', max_examples=200)
settings.register_profile('dev', max_examples=50)


@pytest.fixture
def tmp_manifest_dir(tmp_path):
    """Create a temporary directory for manifest operations."""
    return tmp_path


@pytest.fixture
def sample_python_code_clean():
    """Sample clean Python code with all required annotations."""
    return '''
"""Module docstring.

speech_act: ASSERTIVE
computability_class: FINITE
abstraction_bargain: Simplifies complex logic
"""

def helper(x: int) -> int:
    """Helper function.
    
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Wraps increment operation
    """
    # Loop invariant: i increases by 1 each iteration
    for i in range(x):
        assert i >= 0
    return x + 1
'''


@pytest.fixture
def sample_python_code_bare_except():
    """Sample code with bare except clause."""
    return '''
def risky():
    try:
        pass
    except:
        pass
'''


@pytest.fixture
def sample_python_code_except_exception_pass():
    """Sample code with except Exception: pass."""
    return '''
def swallow():
    try:
        pass
    except Exception:
        pass
'''


@pytest.fixture
def sample_python_code_loop_no_invariant():
    """Sample code with loop but no invariant comment."""
    return '''
def iterate(n):
    for i in range(n):
        print(i)
'''


@pytest.fixture
def sample_python_code_loop_with_invariant():
    """Sample code with loop and invariant comment."""
    return '''
def iterate(n):
    # Loop invariant: i increases monotonically
    for i in range(n):
        print(i)
'''


@pytest.fixture
def sample_python_code_module_dict_literal():
    """Sample code with module-level dict literal without Lock."""
    return '''
_cache = {}

def get_cached(key):
    return _cache.get(key)
'''


@pytest.fixture
def sample_python_code_module_dict_call():
    """Sample code with module-level dict() call without Lock."""
    return '''
_cache = dict()

def get_cached(key):
    return _cache.get(key)
'''


@pytest.fixture
def sample_python_code_module_defaultdict():
    """Sample code with module-level defaultdict without Lock."""
    return '''
from collections import defaultdict

_cache = defaultdict(list)

def get_cached(key):
    return _cache[key]
'''


@pytest.fixture
def sample_python_code_module_dict_with_lock():
    """Sample code with module-level dict protected by Lock."""
    return '''
import threading

_lock = threading.Lock()
_cache = {}

def get_cached(key):
    with _lock:
        return _cache.get(key)
'''


@pytest.fixture
def sample_python_code_nested_loops_no_annotation():
    """Sample code with nested loops and no complexity annotation."""
    return '''
def process(matrix):
    result = []
    for row in matrix:
        for item in row:
            result.append(item * 2)
    return result
'''


@pytest.fixture
def sample_python_code_nested_loops_with_annotation():
    """Sample code with nested loops and complexity annotation."""
    return '''
def process(matrix):
    """Process matrix.
    
    Complexity: O(n*m)
    """
    result = []
    for row in matrix:
        for item in row:
            result.append(item * 2)
    return result
'''


@pytest.fixture
def sample_python_code_missing_speech_act():
    """Sample code with public function missing speech_act."""
    return '''
def public_function(x):
    """A function without speech_act.
    
    computability_class: FINITE
    abstraction_bargain: Simplifies input
    """
    return x * 2
'''


@pytest.fixture
def sample_python_code_complete_praxis():
    """Sample code with all three praxis fields."""
    return '''
def complete_function(x):
    """A complete function.
    
    speech_act: ASSERTIVE
    computability_class: FINITE
    abstraction_bargain: Doubles the input
    """
    return x * 2
'''


# ── amplify end-to-end scratch environment ──────────────────────────────────
@pytest.fixture
def amplify_env(tmp_path, monkeypatch):
    """chdir into a scratch project; stub subprocess + pytest + LLM. Returns a control object."""
    monkeypatch.chdir(tmp_path)
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "mod.py").write_text("def f():\n    return 1\n")
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_seed.py").write_text("import pytest\n")

    from conftest_data import GOOD_TESTS
    ctl = types.SimpleNamespace(
        llm_text=GOOD_TESTS, llm_ok=True, pass_rates=[1.0], pytest_calls=0, llm_calls=0,
        out=str(tmp_path / "out"),
    )

    def fake_llm(system, user, config=None, timeout=60):
        ctl.llm_calls += 1
        if not ctl.llm_ok:
            return LLMResult(success=False, text=None, error="boom")
        return LLMResult(success=True, text=ctl.llm_text)

    def fake_pytest(test_dir, venv, report):
        i = min(ctl.pytest_calls, len(ctl.pass_rates) - 1)
        ctl.pytest_calls += 1
        rate = ctl.pass_rates[i]
        return {"passed": int(rate * 10), "failed": 10 - int(rate * 10), "pass_rate": rate, "output": "out"}

    from aionsystem_test import amplify as amp
    from aionsystem_test.config import Config
    from aionsystem_test.llm import LLMResult
    monkeypatch.setattr(amp, "call_llm", fake_llm)
    monkeypatch.setattr(amp, "_run_pytest_in_sandbox", fake_pytest)
    monkeypatch.setattr(amp.subprocess, "run", lambda *a, **k: types.SimpleNamespace(stdout="", stderr="", returncode=0))
    monkeypatch.setattr(amp.subprocess, "check_output", lambda *a, **k: b"pytest==8.0\nhypothesis==6.0\n")
    ctl.cfg = lambda **kw: Config(manifest_dir=ctl.out, cal_compliance=True, fa_compliance=False, max_retries=3, **kw)
    ctl.tmp = tmp_path
    return ctl




# ── real vs mocked classification ───────────────────────────────────────────
# Every test is tagged `real` or `mocked` automatically; rules live in helpers.py (see tests/README.md).
from helpers import classify_item


def pytest_collection_modifyitems(config, items):
    for item in items:
        item.add_marker(getattr(pytest.mark, classify_item(item)))


# ── real loopback HTTP server (no mocks) ─────────────────────────────────────
from loopback import Hostile  # noqa: E402


@pytest.fixture
def hostile():
    """A genuine HTTP server on 127.0.0.1 that a test programs (reply_json / reply_raw / handler)."""
    srv = Hostile()
    yield srv
    srv.close()
