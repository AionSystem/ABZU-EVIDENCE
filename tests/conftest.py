# FILE: /workspace/tests/conftest.py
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
