# FILE: /workspace/tests/unit/test_scanner.py
import pytest
from dataclasses import FrozenInstanceError
from pathlib import Path
import ast

from aionsystem_test.scanner import scan_test_dir, ScanResult
from aionsystem_test.stages import CoverageReport


def test_scan_nonexistent_dir_returns_zero_files():
    result = scan_test_dir('/nonexistent/path/that/does/not/exist')
    assert result.file_count == 0
    assert result.parse_errors == 0

def test_scan_empty_dir_returns_zero_files(tmp_path):
    result = scan_test_dir(str(tmp_path))
    assert result.file_count == 0

def test_scan_recognizes_pytest_import(tmp_path):
    test_file = tmp_path / 'test_example.py'
    test_file.write_text('import pytest\n\ndef test_something():\n    pass\n')
    
    result = scan_test_dir(str(tmp_path))
    assert 'pytest' in result.recognized_imports

def test_scan_counts_parse_errors(tmp_path):
    invalid_file = tmp_path / 'invalid.py'
    invalid_file.write_text('def broken(\n    # Missing closing paren\n')
    
    result = scan_test_dir(str(tmp_path))
    assert result.parse_errors == 1

def test_scan_parse_error_does_not_crash(tmp_path):
    # Create one invalid and one valid file
    invalid_file = tmp_path / 'invalid.py'
    invalid_file.write_text('def broken(\n')
    
    valid_file = tmp_path / 'valid.py'
    valid_file.write_text('import pytest\n')
    
    result = scan_test_dir(str(tmp_path))
    assert result.file_count == 2
    assert 'pytest' in result.recognized_imports

def test_scan_result_is_frozen(tmp_path):
    test_file = tmp_path / 'test_example.py'
    test_file.write_text('import pytest\n')
    
    result = scan_test_dir(str(tmp_path))
    with pytest.raises(FrozenInstanceError):
        result.file_count = 999

def test_scan_coverage_report_populated(tmp_path):
    test_file = tmp_path / 'test_example.py'
    test_file.write_text('import pytest\n')
    
    result = scan_test_dir(str(tmp_path))
    assert isinstance(result.coverage_report, CoverageReport)

def test_scan_composite_testable_fraction_populated(tmp_path):
    test_file = tmp_path / 'test_example.py'
    test_file.write_text('import pytest\n')
    
    result = scan_test_dir(str(tmp_path))
    assert 0.0 <= result.coverage_report.composite_testable_fraction <= 1.0

def test_scan_schema_version_in_result(tmp_path):
    test_file = tmp_path / 'test_example.py'
    test_file.write_text('import pytest\n')
    
    result = scan_test_dir(str(tmp_path))
    assert result.schema_version == '1.3'

def test_scan_loop_invariant_docstring_present():
    assert 'IMPORT_ACCUMULATION_INVARIANT' in scan_test_dir.__doc__

def test_scan_recurses_into_subdirectories(tmp_path):
    # Create a file in root
    root_file = tmp_path / 'root.py'
    root_file.write_text('import pytest\n')
    
    # Create a subdirectory with a file
    subdir = tmp_path / 'subdir'
    subdir.mkdir()
    subdir_file = subdir / 'nested.py'
    subdir_file.write_text('import hypothesis\n')
    
    # Recursive scan should find both
    result = scan_test_dir(str(tmp_path))
    assert result.file_count == 2
    assert {'pytest', 'hypothesis'} <= result.recognized_imports

def test_scan_non_py_files_excluded(tmp_path):
    # Create various file types
    py_file = tmp_path / 'test.py'
    py_file.write_text('import pytest\n')
    
    txt_file = tmp_path / 'readme.txt'
    txt_file.write_text('hello')
    
    json_file = tmp_path / 'data.json'
    json_file.write_text('{}')
    
    pyc_file = tmp_path / 'compiled.pyc'
    pyc_file.write_bytes(b'\x00\x01')
    
    result = scan_test_dir(str(tmp_path))
    assert result.file_count == 1

def test_scan_empty_py_file_no_parse_error(tmp_path):
    empty_file = tmp_path / 'empty.py'
    empty_file.write_text('')
    
    result = scan_test_dir(str(tmp_path))
    assert result.file_count == 1
    assert result.parse_errors == 0
