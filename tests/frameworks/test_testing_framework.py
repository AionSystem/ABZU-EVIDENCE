"""Guards the Testing Framework spec filed in frameworks/testing/: its embedded Python skeleton must run and
behave as section 7.1 of the spec says. The spec file is verbatim and never edited; if a later version
replaces it, update FILE and the expectations together."""
import importlib.util
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
FILE = ROOT / "frameworks" / "testing" / "TESTING-FRAMEWORK-v0.5.md"


@pytest.fixture(scope="module")
def tf(tmp_path_factory):
    block = re.search(r"```python\n(.*?)\n```", FILE.read_text(encoding="utf-8"), re.S)
    assert block, "the spec has no Python block"
    path = tmp_path_factory.mktemp("tf") / "testing_framework_spec.py"
    path.write_text(block.group(1), encoding="utf-8")
    spec = importlib.util.spec_from_file_location("testing_framework_spec", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["testing_framework_spec"] = mod
    try:
        spec.loader.exec_module(mod)
        yield mod
    finally:
        sys.modules.pop("testing_framework_spec", None)


def make(tf, **kw):
    base = dict(name="t", subject=tf.SubjectKind.SOFTWARE, purpose=tf.Purpose.DEFECT_DISCOVERY,
                interpretation=tf.Interpretation.CRITERION, stakes=tf.Stakes.LOW, execution=tf.Execution.DYNAMIC,
                delivery=tf.Delivery.AUTOMATED, use=tf.Use.RELEASE_DECISION, standard="x")
    base.update(kw)
    return tf.UnifiedSpec(**base)


def ok_software(tf, **kw):
    return make(tf, oracle=tf.OracleKind.SPECIFIED, quality=tf.Quality.FUNCTIONAL_SUITABILITY,
                level=tf.Level.COMPONENT, **kw)


def test_the_spec_declares_its_taxonomy_version(tf):
    assert tf.TAXONOMY_VERSION == "0.5"


def test_person_without_a_construct_is_blocked(tf):
    r = make(tf, subject=tf.SubjectKind.PERSON, purpose=tf.Purpose.SUMMATIVE).validate()
    assert r.status is tf.Status.BLOCKED and any("construct" in e for e in r.errors)


def test_dynamic_test_without_an_oracle_is_blocked(tf):
    r = make(tf).validate()
    assert r.status is tf.Status.BLOCKED and any("oracle" in e for e in r.errors)


def test_regression_without_a_change_relation_is_blocked(tf):
    r = make(tf, purpose=tf.Purpose.REGRESSION, oracle=tf.OracleKind.BASELINE,
             quality=tf.Quality.FUNCTIONAL_SUITABILITY, level=tf.Level.COMPONENT).validate()
    assert r.status is tf.Status.BLOCKED and any("change_relation" in e for e in r.errors)


def test_no_evidence_is_not_assessed_never_clean(tf):
    r = ok_software(tf).validate()
    assert r.status is tf.Status.NOT_ASSESSED and r.not_assessed and not r.errors


def test_a_declared_bypass_is_bypassed_not_clean_and_not_unassessed(tf):
    r = ok_software(tf, declared_bypasses=["mutation run skipped"]).validate()
    assert r.status is tf.Status.BYPASSED


def test_a_document_cannot_be_executed(tf):
    r = make(tf, subject=tf.SubjectKind.DOCUMENT).validate()
    assert r.status is tf.Status.BLOCKED and any("cannot be executed" in e for e in r.errors)


def test_manifest_hash_is_stable_and_order_independent(tf):
    a = ok_software(tf, techniques={tf.Technique.BLACK_BOX, tf.Technique.WHITE_BOX})
    b = ok_software(tf, techniques={tf.Technique.WHITE_BOX, tf.Technique.BLACK_BOX})
    assert a.manifest_hash() == a.manifest_hash() == b.manifest_hash()
    assert re.fullmatch(r"[0-9a-f]{64}", a.manifest_hash())


def test_manifest_hash_changes_when_the_spec_changes(tf):
    assert ok_software(tf).manifest_hash() != ok_software(tf, stakes=tf.Stakes.HIGH).manifest_hash()


def test_status_order_puts_blocked_first_and_clean_last(tf):
    names = [s.name for s in tf.Status]
    assert names[0] == "BLOCKED" and names[-1] == "CLEAN" and "BYPASSED" in names and "NOT_ASSESSED" in names


def test_the_five_package_stages_are_named_in_the_spec_mapping():
    text = FILE.read_text(encoding="utf-8")
    from abzu_evidence.stages import TESTING_STAGES
    for stage in TESTING_STAGES:
        assert stage in text, f"stage {stage} missing from spec section 10.4"
