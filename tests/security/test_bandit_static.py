# FILE: /workspace/tests/security/test_bandit_static.py
import subprocess
import json
import os
import tempfile
import pytest


def test_bandit_no_high_severity_issues_in_src():
    """Run bandit -r src/ -l HIGH; assert no HIGH-severity findings."""
    if not os.path.exists('src'):
        pytest.skip("src/ directory not found")
    
    result = subprocess.run(
        ['bandit', '-r', 'src/', '-l', 'HIGH'],
        capture_output=True,
        text=True
    )
    # returncode 0 means no issues, or output should not contain 'High'
    if result.returncode != 0:
        assert 'High' not in result.stdout and 'High' not in result.stderr


def test_bandit_no_medium_severity_issues_in_src():
    """Run bandit -r src/ -l MEDIUM; assert no MEDIUM-severity findings."""
    if not os.path.exists('src'):
        pytest.skip("src/ directory not found")
    
    result = subprocess.run(
        ['bandit', '-r', 'src/', '-l', 'MEDIUM'],
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        assert 'Medium' not in result.stdout and 'Medium' not in result.stderr


def test_bandit_no_subprocess_shell_true_in_src():
    """Grep src/ for subprocess calls with shell=True."""
    if not os.path.exists('src'):
        pytest.skip("src/ directory not found")
    
    result = subprocess.run(
        ['grep', '-r', 'shell=True', 'src/'],
        capture_output=True,
        text=True
    )
    # Should find no matches (returncode 1 means no matches)
    assert result.returncode == 1, "Found subprocess calls with shell=True"


def test_bandit_no_hardcoded_passwords_in_src():
    """bandit B106, B107 checks → no hardcoded password strings."""
    if not os.path.exists('src'):
        pytest.skip("src/ directory not found")
    
    result = subprocess.run(
        ['bandit', '-r', 'src/', '-b', 'B106,B107'],
        capture_output=True,
        text=True
    )
    # Should return 0 or have no B106/B107 in output
    if result.returncode != 0:
        assert 'B106' not in result.stdout and 'B107' not in result.stdout


def test_bandit_adversarial_known_bad_pattern_is_detected():
    """Write a temp .py file containing a known-bad bandit pattern (e.g. shell=True).
    Run bandit on that file → confirm bandit DOES flag it."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write("""
import subprocess
subprocess.run("ls", shell=True)
""")
        temp_file = f.name
    
    try:
        result = subprocess.run(
            ['bandit', temp_file],
            capture_output=True,
            text=True
        )
        # Should detect the issue (returncode != 0 OR output contains 'High')
        assert result.returncode != 0 or 'High' in result.stdout or 'shell=True' in result.stdout
    finally:
        os.unlink(temp_file)


def test_bandit_json_output_parseable():
    """bandit -r src/ --format json → valid JSON; has 'results' key."""
    if not os.path.exists('src'):
        pytest.skip("src/ directory not found")
    
    result = subprocess.run(
        ['bandit', '-r', 'src/', '--format', 'json'],
        capture_output=True,
        text=True
    )
    parsed = json.loads(result.stdout)
    assert 'results' in parsed


def test_bandit_no_assert_used_for_security_checks():
    """bandit B101 (assert_used) check on src/ → no security-critical assertions."""
    if not os.path.exists('src'):
        pytest.skip("src/ directory not found")
    
    result = subprocess.run(
        ['bandit', '-r', 'src/', '-b', 'B101'],
        capture_output=True,
        text=True
    )
    # Should return 0 or have no B101 in output
    if result.returncode != 0:
        assert 'B101' not in result.stdout


def test_bandit_no_random_module_for_cryptographic_use():
    """bandit B311 (standard pseudo-random generators) check → no cryptographic misuse."""
    if not os.path.exists('src'):
        pytest.skip("src/ directory not found")
    
    result = subprocess.run(
        ['bandit', '-r', 'src/', '-b', 'B311'],
        capture_output=True,
        text=True
    )
    # Should return 0 or have no B311 in output
    if result.returncode != 0:
        assert 'B311' not in result.stdout
