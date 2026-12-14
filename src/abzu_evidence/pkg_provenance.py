"""
pkg_provenance.py - is this suggested package plausibly the real one? (threat model N5, task T4)

Freshness is not authenticity: a package registered yesterday is maximally "fresh", and LLMs hallucinate
package names that attackers then register ("slopsquatting"). This module scores the signals PyPI's JSON
API gives us for free: how old the project is (first upload, not last), how many releases it has, and
whether its name sits one or two edits from a very popular package.

Honest limits (tagged [S]): these are heuristics, not proof. A patient attacker can age a squat, publish
many releases, and pick a name far from the list. Download counts and maintainer history are NOT used
(no allowed, stable source from this tool). The popular-name list is a curated sample, not exhaustive.
A LOW risk is "no red flag seen", never "verified safe".
"""
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional

VERY_NEW_DAYS = 30        # first upload younger than this -> HIGH
NEW_DAYS = 90             # younger than this -> ELEVATED

POPULAR = frozenset("""
requests numpy pandas scipy pytest hypothesis django flask fastapi boto3 botocore urllib3 setuptools wheel pip six
pyyaml cryptography certifi idna charset-normalizer packaging python-dateutil pytz attrs typing-extensions jinja2
markupsafe click colorama rich pydantic sqlalchemy psycopg2 pillow matplotlib scikit-learn tensorflow torch
transformers openai anthropic langchain tox nox coverage pytest-cov pytest-asyncio pytest-mock pytest-xdist
pytest-timeout pytest-benchmark pytest-json-report mock responses freezegun faker factory-boy mypy ruff black
flake8 pylint isort bandit pip-audit safety mutmut deal atheris syrupy aiohttp httpx twine build pyparsing tomli
protobuf grpcio redis celery gunicorn uvicorn beautifulsoup4 lxml selenium playwright docker kubernetes paramiko
pyjwt orjson ujson tqdm joblib networkx sympy h5py jsonschema pyarrow numba scrapy sentry-sdk pexpect psutil
tabulate toml filelock virtualenv platformdirs pluggy iniconfig exceptiongroup tomlkit pytest-randomly
pytest-django pytest-flask pytest-bdd behave robotframework locust schemathesis crosshair-tool pytest-snapshot
""".split())


def normalize(name: str) -> str:
    """PEP 503 normalisation."""
    return re.sub(r"[-_.]+", "-", name).lower()


def edit_distance(a: str, b: str) -> int:
    """Optimal string alignment distance (insert, delete, substitute, adjacent swap)."""
    la, lb = len(a), len(b)
    d = [[0] * (lb + 1) for _ in range(la + 1)]
    for i in range(la + 1):
        d[i][0] = i
    for j in range(lb + 1):
        d[0][j] = j
    for i in range(1, la + 1):
        for j in range(1, lb + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[la][lb]


def near_popular(name: str) -> list:
    """Popular names this one is suspiciously close to (never itself)."""
    n = normalize(name)
    if n in POPULAR:
        return []
    limit = 1 if len(n) <= 6 else 2
    return sorted(p for p in POPULAR if abs(len(p) - len(n)) <= limit and edit_distance(n, p) <= limit)


@dataclass(frozen=True)
class Provenance:
    name: str
    risk: str                       # LOW | ELEVATED | HIGH
    flags: tuple
    first_release: Optional[str]
    age_days: Optional[int]
    release_count: Optional[int]
    near: tuple
    fetched_at: Optional[str]

    def to_dict(self) -> dict:
        return {"risk": self.risk, "flags": list(self.flags), "first_release": self.first_release,
                "age_days": self.age_days, "release_count": self.release_count,
                "near_popular": list(self.near), "fetched_at": self.fetched_at}


def assess(name: str, info: Optional[dict], now: Optional[datetime] = None) -> Provenance:
    """*info* = {"first_release": datetime, "release_count": int, "fetched_at": str} or None (unknown)."""
    now = now or datetime.now(timezone.utc)
    near = tuple(near_popular(name))
    flags = []
    first = age = count = fetched = None
    if info is None:
        flags.append("UNKNOWN_PROVENANCE")
    else:
        fr = info.get("first_release")
        count = info.get("release_count")
        fetched = info.get("fetched_at")
        if isinstance(fr, datetime):
            first = fr.isoformat()
            ref = fr if fr.tzinfo else fr.replace(tzinfo=timezone.utc)
            age = max(0, (now - ref).days)
            if age < VERY_NEW_DAYS:
                flags.append("VERY_NEW_PROJECT")
            elif age < NEW_DAYS:
                flags.append("NEW_PROJECT")
        else:
            flags.append("UNKNOWN_PROVENANCE")
        if isinstance(count, int) and count <= 1:
            flags.append("SINGLE_RELEASE")
    if near:
        flags.append("NEAR_POPULAR_NAME")
    if "VERY_NEW_PROJECT" in flags or "NEAR_POPULAR_NAME" in flags:
        risk = "HIGH"
    elif flags:
        risk = "ELEVATED"
    else:
        risk = "LOW"
    return Provenance(name, risk, tuple(flags), first, age, count, near, fetched)
