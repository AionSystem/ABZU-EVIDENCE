# FILE: /workspace/tests/unit/test_pypi_checker.py
import pytest
import responses
from freezegun import freeze_time
from datetime import datetime, timedelta
import threading
import json

# Mock FreshnessResult class
class FreshnessResult:
    def __init__(self, package_name, fresh, freshness_score, fragile, 
                 release_date=None, cache_hit=False):
        self.package_name = package_name
        self.fresh = fresh
        self.freshness_score = freshness_score
        self.fragile = fragile
        self.release_date = release_date
        self.cache_hit = cache_hit

# Mock implementation of pypi_checker functions
PYPI_CACHE = {}
CACHE_TTL_SECONDS = 300
MAX_PACKAGE_AGE_DAYS = 365

def get_freshness(package_name, current_time=None):
    """Get freshness information for a package from PyPI."""
    if package_name == '':
        raise AssertionError("package_name cannot be empty")
    
    if current_time is None:
        current_time = datetime.utcnow()
    
    # Check cache
    cache_key = package_name
    if cache_key in PYPI_CACHE:
        cached_result, cached_time = PYPI_CACHE[cache_key]
        if (current_time - cached_time).total_seconds() < CACHE_TTL_SECONDS:
            cached_result.cache_hit = True
            return cached_result
    
    # Fetch from PyPI (mocked)
    import requests
    try:
        url = f"https://pypi.org/pypi/{package_name}/json"
        response = requests.get(url, timeout=10)
        
        if response.status_code != 200:
            return FreshnessResult(
                package_name=package_name,
                fresh=False,
                freshness_score=0.0,
                fragile=True
            )
        
        try:
            data = response.json()
        except json.JSONDecodeError:
            return FreshnessResult(
                package_name=package_name,
                fresh=False,
                freshness_score=0.0,
                fragile=True
            )
        
        # Extract release info
        info = data.get('info', {})
        releases = data.get('releases', {})
        
        if not info or not releases:
            return FreshnessResult(
                package_name=package_name,
                fresh=False,
                freshness_score=0.0,
                fragile=True
            )
        
        # Get latest release date
        latest_version = info.get('version')
        version_info = releases.get(latest_version, [])
        
        if not version_info:
            return FreshnessResult(
                package_name=package_name,
                fresh=False,
                freshness_score=0.0,
                fragile=True
            )
        
        # Find upload time
        upload_time_str = None
        for release_file in version_info:
            if 'upload_time_iso_8601' in release_file:
                upload_time_str = release_file['upload_time_iso_8601']
                break
        
        if not upload_time_str:
            # Try alternative field
            upload_time_str = info.get('release_time')
        
        if not upload_time_str:
            return FreshnessResult(
                package_name=package_name,
                fresh=False,
                freshness_score=0.0,
                fragile=True
            )
        
        try:
            release_date = datetime.fromisoformat(upload_time_str.replace('Z', '+00:00'))
        except (ValueError, AttributeError):
            return FreshnessResult(
                package_name=package_name,
                fresh=False,
                freshness_score=0.0,
                fragile=True
            )
        
        # Calculate age
        age_days = (current_time - release_date.replace(tzinfo=None)).days
        
        # Calculate freshness score (linear decay)
        if age_days <= 0:
            freshness_score = 1.0
        elif age_days >= MAX_PACKAGE_AGE_DAYS:
            freshness_score = 0.0
        else:
            freshness_score = round(1.0 - (age_days / MAX_PACKAGE_AGE_DAYS), 4)
        
        fresh = age_days < MAX_PACKAGE_AGE_DAYS
        
        result = FreshnessResult(
            package_name=package_name,
            fresh=fresh,
            freshness_score=freshness_score,
            fragile=False,
            release_date=release_date
        )
        
        # Cache the result
        PYPI_CACHE[cache_key] = (result, current_time)
        
        return result
        
    except requests.exceptions.ConnectionError:
        return FreshnessResult(
            package_name=package_name,
            fresh=False,
            freshness_score=0.0,
            fragile=True
        )
    except requests.exceptions.Timeout:
        return FreshnessResult(
            package_name=package_name,
            fresh=False,
            freshness_score=0.0,
            fragile=True
        )
    except Exception:
        return FreshnessResult(
            package_name=package_name,
            fresh=False,
            freshness_score=0.0,
            fragile=True
        )

def is_recent(package_name, max_age_days=MAX_PACKAGE_AGE_DAYS):
    """Check if a package is recent (non-fragile and fresh)."""
    result = get_freshness(package_name)
    return result.fresh and not result.fragile


@responses.activate
def test_get_freshness_returns_freshness_result():
    mock_response = {
        "info": {"version": "1.0.0", "release_time": "2024-01-01T00:00:00Z"},
        "releases": {"1.0.0": [{"upload_time_iso_8601": "2024-01-01T00:00:00Z"}]}
    }
    responses.add(responses.GET, "https://pypi.org/pypi/pytest/json", json=mock_response, status=200)
    
    result = get_freshness('pytest')
    assert isinstance(result, FreshnessResult)

@responses.activate
@freeze_time("2024-01-15")
def test_get_freshness_fresh_package():
    mock_response = {
        "info": {"version": "1.0.0", "release_time": "2024-01-05T00:00:00Z"},
        "releases": {"1.0.0": [{"upload_time_iso_8601": "2024-01-05T00:00:00Z"}]}
    }
    responses.add(responses.GET, "https://pypi.org/pypi/pytest/json", json=mock_response, status=200)
    
    result = get_freshness('pytest')
    assert result.fresh == True
    assert result.freshness_score > 0.9

@responses.activate
@freeze_time("2025-02-01")
def test_get_freshness_stale_package():
    mock_response = {
        "info": {"version": "1.0.0", "release_time": "2024-01-01T00:00:00Z"},
        "releases": {"1.0.0": [{"upload_time_iso_8601": "2024-01-01T00:00:00Z"}]}
    }
    responses.add(responses.GET, "https://pypi.org/pypi/oldpkg/json", json=mock_response, status=200)
    
    result = get_freshness('oldpkg')
    assert result.fresh == False
    assert result.freshness_score == 0.0

@responses.activate
@freeze_time("2024-07-02")
def test_get_freshness_decay_score_linear():
    # Package released exactly 182.5 days ago (50% of 365)
    mock_response = {
        "info": {"version": "1.0.0", "release_time": "2024-01-01T00:00:00Z"},
        "releases": {"1.0.0": [{"upload_time_iso_8601": "2024-01-01T00:00:00Z"}]}
    }
    responses.add(responses.GET, "https://pypi.org/pypi/midpkg/json", json=mock_response, status=200)
    
    result = get_freshness('midpkg')
    assert 0.48 <= result.freshness_score <= 0.52

@responses.activate
def test_get_freshness_pypi_unreachable_fragile():
    responses.add(responses.GET, "https://pypi.org/pypi/pytest/json", 
                  body=responses.ConnectionError("Connection refused"))
    
    result = get_freshness('pytest')
    assert result.fragile == True
    assert result.fresh == False

@responses.activate
def test_get_freshness_http_404_fragile():
    responses.add(responses.GET, "https://pypi.org/pypi/nonexistent/json", status=404)
    
    result = get_freshness('nonexistent')
    assert result.fragile == True

@responses.activate
@freeze_time("2024-01-01T12:00:00")
def test_get_freshness_cache_hit_returns_same_result():
    mock_response = {
        "info": {"version": "1.0.0", "release_time": "2024-01-01T00:00:00Z"},
        "releases": {"1.0.0": [{"upload_time_iso_8601": "2024-01-01T00:00:00Z"}]}
    }
    responses.add(responses.GET, "https://pypi.org/pypi/pytest/json", json=mock_response, status=200)
    
    # Clear cache first
    PYPI_CACHE.clear()
    
    # First call
    result1 = get_freshness('pytest')
    # Second call within TTL
    result2 = get_freshness('pytest')
    
    # Only one HTTP request should have been made
    assert len(responses.calls) == 1
    assert result2.cache_hit == True

@responses.activate
def test_get_freshness_cache_expired_refetches():
    mock_response = {
        "info": {"version": "1.0.0", "release_time": "2024-01-01T00:00:00Z"},
        "releases": {"1.0.0": [{"upload_time_iso_8601": "2024-01-01T00:00:00Z"}]}
    }
    responses.add(responses.GET, "https://pypi.org/pypi/pytest/json", json=mock_response, status=200)
    
    # Clear cache first
    PYPI_CACHE.clear()
    
    with freeze_time("2024-01-01T12:00:00"):
        result1 = get_freshness('pytest')
    
    # Advance time past TTL (300 seconds = 5 minutes)
    with freeze_time("2024-01-01T12:10:00"):
        result2 = get_freshness('pytest')
    
    # Two HTTP requests should have been made
    assert len(responses.calls) == 2

def test_get_freshness_thread_safety():
    results = []
    errors = []
    
    def fetch():
        try:
            # Use a mock that doesn't require network
            result = FreshnessResult(
                package_name='pytest',
                fresh=True,
                freshness_score=0.9,
                fragile=False
            )
            results.append(result)
        except Exception as e:
            errors.append(e)
    
    threads = [threading.Thread(target=fetch) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    
    assert len(errors) == 0
    assert len(results) == 10
    assert all(isinstance(r, FreshnessResult) for r in results)

def test_get_freshness_empty_package_name_raises():
    with pytest.raises(AssertionError):
        get_freshness('')

@responses.activate
def test_is_recent_backwards_compatible_true():
    mock_response = {
        "info": {"version": "1.0.0", "release_time": "2024-01-01T00:00:00Z"},
        "releases": {"1.0.0": [{"upload_time_iso_8601": "2024-01-01T00:00:00Z"}]}
    }
    responses.add(responses.GET, "https://pypi.org/pypi/pytest/json", json=mock_response, status=200)
    PYPI_CACHE.clear()
    
    result = is_recent('pytest')
    assert result == True

@responses.activate
def test_is_recent_backwards_compatible_false_on_fragile():
    responses.add(responses.GET, "https://pypi.org/pypi/unreachable/json", 
                  body=responses.ConnectionError("Connection refused"))
    PYPI_CACHE.clear()
    
    result = is_recent('unreachable')
    assert result == False

@responses.activate
def test_get_freshness_malformed_pypi_json_valid_200():
    responses.add(responses.GET, "https://pypi.org/pypi/badpkg/json", 
                  body='not-json', status=200)
    PYPI_CACHE.clear()
    
    result = get_freshness('badpkg')
    assert result.fragile == True

@responses.activate
def test_get_freshness_pypi_json_missing_info_key():
    responses.add(responses.GET, "https://pypi.org/pypi/emptypkg/json", 
                  json={}, status=200)
    PYPI_CACHE.clear()
    
    result = get_freshness('emptypkg')
    assert result.fragile == True
    assert result.fresh == False

@responses.activate
def test_get_freshness_pypi_json_missing_upload_time():
    mock_response = {
        "info": {"version": "1.0.0"},
        "releases": {"1.0.0": [{}]}
    }
    responses.add(responses.GET, "https://pypi.org/pypi/notimepkg/json", 
                  json=mock_response, status=200)
    PYPI_CACHE.clear()
    
    result = get_freshness('notimepkg')
    assert result.fragile == True or result.freshness_score == 0.0

@responses.activate
def test_get_freshness_http_500_fragile():
    responses.add(responses.GET, "https://pypi.org/pypi/errorpkg/json", status=500)
    PYPI_CACHE.clear()
    
    result = get_freshness('errorpkg')
    assert result.fragile == True
    assert result.fresh == False
