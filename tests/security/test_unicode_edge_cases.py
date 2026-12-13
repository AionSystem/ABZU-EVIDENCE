"""Unicode edge cases across the real package."""
import json

import pytest
import responses

from aionsystem_test.config import Config
from aionsystem_test.llm import call_llm
from aionsystem_test.manifest import write_manifest
from aionsystem_test.scanner import scan_test_dir
from helpers import build_finding, build_register

SAMPLES = ["漢字テスト", "🔒🌍", "null\x00byte", "שלום مرحبا ‮ reversed", "﻿BOM prefix",
           "κόσμε", "é combining", "\ud800 lone surrogate", "A" * 10_000]


@pytest.mark.parametrize("text", SAMPLES)
def test_build_finding_accepts_unicode_with_valid_hash(text):
    f = build_finding(finding=text)
    assert f.finding == text and len(f.finding_hash) == 64


def test_findings_with_unicode_have_distinct_hashes():
    hashes = {build_finding(finding=t).finding_hash for t in SAMPLES}
    assert len(hashes) == len(SAMPLES)


def test_build_register_with_unicode_findings():
    r = build_register([build_finding(finding=t) for t in SAMPLES])
    assert r.total_findings == len(SAMPLES) and len(r.findings_register_hash) == 64


@pytest.mark.parametrize("text", SAMPLES)
def test_manifest_serialises_unicode_and_round_trips(tmp_path, text):
    write_manifest(role="r", input_task_hash="h", smoke_test_issues=[text], manifest_dir=str(tmp_path))
    loaded = json.loads((tmp_path / "compliance_manifest.json").read_text(encoding="utf-8"))
    assert loaded["smoke_test_issues"] == [text]


@responses.activate
@pytest.mark.parametrize("system,user", [("日本語システムプロンプト", "user"), ("sys", "Hello 世界 مرحبا 🌍"),
                                         ("sys\x00", "user\ud800")])
def test_call_llm_unicode_prompts(system, user):
    responses.add(responses.POST, "http://x.test/v1", json={"choices": [{"message": {"content": "응답 ✅"}}]})
    r = call_llm(system, user, Config(llm_url="http://x.test/v1"))
    assert r.success and r.text == "응답 ✅"


def test_config_unicode_manifest_dir():
    assert Config(manifest_dir="/tmp/テスト").manifest_dir == "/tmp/テスト"


def test_manifest_written_into_unicode_directory(tmp_path):
    d = tmp_path / "テスト🌍"
    write_manifest(role="r", input_task_hash="h", manifest_dir=str(d))
    assert (d / "compliance_manifest.json").exists()


def test_scan_unicode_py_content(tmp_path):
    (tmp_path / "test_u.py").write_text("# -*- coding: utf-8 -*-\nimport pytest\nmsg = '你好世界'\n", encoding="utf-8")
    r = scan_test_dir(str(tmp_path))
    assert r.file_count == 1 and r.parse_errors == 0 and "pytest" in r.recognized_imports


def test_scan_invalid_utf8_file_does_not_crash(tmp_path):
    (tmp_path / "test_bad.py").write_bytes(b"import pytest\nx = '\xff\xfe'\n")
    r = scan_test_dir(str(tmp_path))
    assert r.file_count == 1  # decoded with errors="replace"


def test_scan_unicode_filename(tmp_path):
    (tmp_path / "test_日本語.py").write_text("import pytest\n")
    assert scan_test_dir(str(tmp_path)).file_count == 1
