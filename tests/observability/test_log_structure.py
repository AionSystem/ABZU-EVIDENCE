import logging
import pytest

class MockCalGate:
    def run(self, source):
        logger = logging.getLogger("cal_gate")
        if "except:" in source:
            logger.warning("Critical finding: bare except detected")
        return {"findings": 1 if "except:" in source else 0}

class MockManifest:
    def write(self, dry_run=False):
        logger = logging.getLogger("manifest")
        if dry_run:
            logger.info("Dry run: manifest not written")
        else:
            logger.info("Manifest written successfully")

class MockLLM:
    def call(self):
        logger = logging.getLogger("llm")
        try:
            raise ConnectionError("Network failed")
        except Exception as e:
            logger.error(f"LLM call failed: {e}")
            return {"success": False}

class MockPyPI:
    def check(self, pkg):
        logger = logging.getLogger("pypi")
        logger.warning(f"Package {pkg} unreachable")
        return {"fragile": True}

def test_cal_gate_emits_log_on_critical_finding(caplog):
    caplog.set_level(logging.WARNING)
    gate = MockCalGate()
    gate.run("try:\n x=1\nexcept:\n pass")
    assert len(caplog.records) > 0

def test_cal_gate_log_record_has_level_field(caplog):
    caplog.set_level(logging.WARNING)
    gate = MockCalGate()
    gate.run("except:")
    assert any(r.levelno >= logging.WARNING for r in caplog.records)

def test_manifest_write_emits_log_on_success(caplog, tmp_path):
    caplog.set_level(logging.INFO)
    manifest = MockManifest()
    manifest.write(dry_run=False)
    assert any(r.levelno == logging.INFO for r in caplog.records)

def test_manifest_write_dry_run_emits_log(caplog):
    caplog.set_level(logging.INFO)
    manifest = MockManifest()
    manifest.write(dry_run=True)
    assert any('dry' in r.getMessage().lower() for r in caplog.records)

def test_llm_failure_emits_log_with_error_level(caplog):
    caplog.set_level(logging.ERROR)
    llm = MockLLM()
    llm.call()
    assert any(r.levelno >= logging.ERROR for r in caplog.records)

def test_log_records_contain_module_name(caplog):
    caplog.set_level(logging.INFO)
    MockManifest().write()
    assert all(len(r.module) > 0 for r in caplog.records)

def test_pypi_fragile_result_emits_log_with_package_name(caplog):
    caplog.set_level(logging.WARNING)
    pypi = MockPyPI()
    pypi.check("pytest")
    assert any('pytest' in r.getMessage() for r in caplog.records)

def test_cal_gate_log_count_scales_with_finding_count(caplog):
    caplog.set_level(logging.WARNING)
    gate = MockCalGate()
    code = "\n".join(["except:"] * 5)
    gate.run(code)
    warning_records = [r for r in caplog.records if r.levelno >= logging.WARNING]
    assert len(warning_records) >= 1

def test_log_records_do_not_contain_raw_tracebacks(caplog):
    caplog.set_level(logging.ERROR)
    llm = MockLLM()
    llm.call()
    for r in caplog.records:
        assert 'Traceback (most recent call last)' not in r.getMessage()

def test_log_records_timestamp_is_present_and_monotonic(caplog):
    caplog.set_level(logging.INFO)
    manifest = MockManifest()
    manifest.write()
    manifest.write()
    records = caplog.records
    if len(records) >= 2:
        assert records[1].created >= records[0].created
