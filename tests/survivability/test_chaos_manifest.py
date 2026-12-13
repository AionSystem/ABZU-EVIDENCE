"""Chaos tests for write_manifest — real module under filesystem failure."""
import errno
import json
import os
import threading
from pathlib import Path

import pytest

from aionsystem_test.forge_audit import merge_gate_registers
from aionsystem_test.manifest import write_manifest
from helpers import build_register


def write(d, role="test", **kw):
    fr = merge_gate_registers(build_register(), build_register())
    return write_manifest(role=role, input_task_hash="h", forge_result=fr, manifest_dir=str(d), **kw)


def test_corrupted_prev_is_replaced_on_rotation(tmp_path):
    write(tmp_path, "first")
    (tmp_path / "compliance_manifest.json.prev").write_bytes(b"\x00\x01\x02invalid")
    write(tmp_path, "second")
    assert json.loads((tmp_path / "compliance_manifest.json.prev").read_text())["role"] == "first"


def test_zero_byte_prev_is_replaced_on_rotation(tmp_path):
    write(tmp_path, "first")
    (tmp_path / "compliance_manifest.json.prev").write_bytes(b"")
    write(tmp_path, "second")
    assert json.loads((tmp_path / "compliance_manifest.json.prev").read_text())["role"] == "first"


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file permissions")
def test_readonly_prev_raises_permission_error(tmp_path):
    write(tmp_path, "first")
    write(tmp_path, "second")
    prev = tmp_path / "compliance_manifest.json.prev"
    os.chmod(prev, 0o444)
    try:
        with pytest.raises(PermissionError):
            write(tmp_path, "third")
    finally:
        os.chmod(prev, 0o644)


def test_nonexistent_manifest_dir_is_created(tmp_path):
    d = tmp_path / "a" / "b"
    write(d)
    assert (d / "compliance_manifest.json").exists()


def test_unwritable_manifest_dir_raises_oserror(tmp_path):
    blocker = tmp_path / "file"
    blocker.write_text("x")
    with pytest.raises(OSError):
        write(blocker / "sub")


def test_disk_full_mid_write_keeps_previous_manifest_and_leaves_no_temp(tmp_path, monkeypatch):
    write(tmp_path, "good")
    before = (tmp_path / "compliance_manifest.json").read_text()

    def enospc(self, *a, **k):
        raise OSError(errno.ENOSPC, "No space left on device")

    monkeypatch.setattr(Path, "write_text", enospc)
    with pytest.raises(OSError) as exc:
        write(tmp_path, "doomed")
    assert exc.value.errno == errno.ENOSPC
    monkeypatch.undo()
    assert (tmp_path / "compliance_manifest.json").read_text() == before
    assert [p.name for p in tmp_path.iterdir() if p.name.endswith(".tmp")] == []


def test_concurrent_writes_never_produce_invalid_json(tmp_path):
    errors = []

    def writer(i):
        try:
            for _ in range(10):
                write(tmp_path, f"thread_{i}")
        except Exception as e:  # pragma: no cover
            errors.append(e)

    threads = [threading.Thread(target=writer, args=(i,)) for i in range(4)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    assert not errors
    data = json.loads((tmp_path / "compliance_manifest.json").read_text())
    assert data["role"].startswith("thread_") and len(data["integrity_seal"]) == 64
    assert list(tmp_path.glob("*.tmp")) == []
