import subprocess
import json
import pytest

def test_safety_no_known_cves_in_requests():
    result = subprocess.run(
        ["safety", "check", "requests>=2.28", "--json"],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        assert True
    else:
        data = json.loads(result.stdout)
        vulnerabilities = data.get('vulnerabilities', [])
        requests_vulns = [v for v in vulnerabilities if 'requests' in v.get('package_name', '').lower()]
        assert len(requests_vulns) == 0, f"Found CVEs in requests: {requests_vulns}"

def test_safety_no_known_cves_in_pytest_json_report():
    result = subprocess.run(
        ["safety", "check", "pytest-json-report", "--json"],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        assert True
    else:
        data = json.loads(result.stdout)
        vulnerabilities = data.get('vulnerabilities', [])
        pkg_vulns = [v for v in vulnerabilities if 'pytest-json-report' in v.get('package_name', '').lower()]
        assert len(pkg_vulns) == 0

def test_safety_full_requirements_scan():
    result = subprocess.run(
        ["safety", "check", "-r", "requirements.txt", "--json"],
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        data = json.loads(result.stdout)
        vulnerabilities = data.get('vulnerabilities', [])
        critical_vulns = [v for v in vulnerabilities if v.get('severity') == 'CRITICAL']
        assert len(critical_vulns) == 0, f"Critical CVEs found: {critical_vulns}"
    else:
        assert True

def test_safety_report_is_parseable_json():
    result = subprocess.run(
        ["safety", "check", "--json"],
        capture_output=True,
        text=True
    )
    try:
        data = json.loads(result.stdout)
        assert 'vulnerabilities' in data or 'meta' in data or isinstance(data, list)
    except json.JSONDecodeError:
        pytest.fail("Safety output is not valid JSON")
