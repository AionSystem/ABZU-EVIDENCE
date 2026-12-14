"""Input validation helper.

Public functions validate arguments with real exceptions rather than ``assert`` (asserts are
stripped under ``python -O``, which would silently remove every precondition check).
"""


def require(condition: object, message: str) -> None:
    """Raise ValueError(message) unless *condition* is truthy."""
    if not condition:
        raise ValueError(message)
