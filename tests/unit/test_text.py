"""strip_code_fence: outer fence only, never a character-set strip."""
import pytest

from aionsystem_test._text import strip_code_fence
from aionsystem_test.amplify import _clean_code


@pytest.mark.parametrize("raw,expected", [
    ("```json\n[\"a\"]\n```", '["a"]'),
    ("```\n[1]\n```", "[1]"),
    ("```python\nx = 1\n```", "x = 1"),
    ("  [1]  ", "[1]"),
    ("", ""),
    ("```", ""),
    ("```json", ""),
    ("jsonschema\npytest", "jsonschema\npytest"),          # a char-set lstrip would eat the 'j'
    ("```\njsonschema\n```", "jsonschema"),
    ("```python\ndef f():\n    \"\"\"\n    ```\n    x\n    ```\n    \"\"\"\n```", 'def f():\n    """\n    ```\n    x\n    ```\n    """'),
])
def test_strip_code_fence(raw, expected):
    assert strip_code_fence(raw) == expected


def test_clean_code_adds_single_trailing_newline():
    assert _clean_code("```python\nx = 1\n```") == "x = 1\n"
    assert _clean_code("") == ""
