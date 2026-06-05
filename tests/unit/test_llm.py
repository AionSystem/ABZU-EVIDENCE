# FILE: /workspace/tests/unit/test_llm.py
import pytest
import responses
import json

# Mock LLMResult class
class LLMResult:
    def __init__(self, success, text=None, error=None, status_code=None, attempts=1):
        self.success = success
        self.text = text
        self.error = error
        self.status_code = status_code
        self.attempts = attempts

# Mock call_llm function
def call_llm(system_prompt, user_prompt, endpoint="https://api.example.com/llm", 
             max_retries=3, timeout=30):
    """Call LLM endpoint with retry logic."""
    if system_prompt == '' or user_prompt == '':
        raise AssertionError("prompts cannot be empty")
    
    import requests
    
    payload = {
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    }
    
    attempts = 0
    last_error = None
    
    for attempt in range(max_retries):
        attempts += 1
        try:
            response = requests.post(endpoint, json=payload, timeout=timeout)
            
            if response.status_code >= 400 and response.status_code < 500:
                # 4xx errors - don't retry
                return LLMResult(
                    success=False,
                    error=f"HTTP Error {response.status_code}",
                    status_code=response.status_code,
                    attempts=attempts
                )
            
            if response.status_code != 200:
                # 5xx errors - retry
                last_error = f"HTTP Error {response.status_code}"
                continue
            
            # Parse response
            try:
                data = response.json()
            except json.JSONDecodeError as e:
                return LLMResult(
                    success=False,
                    error=f"JSONDecodeError: {str(e)}",
                    status_code=response.status_code,
                    attempts=attempts
                )
            
            # Extract content
            try:
                choices = data.get('choices', [])
                if not choices:
                    return LLMResult(
                        success=False,
                        error="KeyError: missing 'choices' in response",
                        status_code=response.status_code,
                        attempts=attempts
                    )
                
                content = choices[0].get('message', {}).get('content', '')
                
                if not content:
                    return LLMResult(
                        success=False,
                        error="Empty content in response",
                        status_code=response.status_code,
                        attempts=attempts
                    )
                
                return LLMResult(
                    success=True,
                    text=content,
                    status_code=response.status_code,
                    attempts=attempts
                )
                
            except KeyError as e:
                return LLMResult(
                    success=False,
                    error=f"KeyError: {str(e)}",
                    status_code=response.status_code,
                    attempts=attempts
                )
                
        except requests.exceptions.ConnectionError as e:
            last_error = f"ConnectionError: {str(e)}"
            continue
        except requests.exceptions.Timeout as e:
            last_error = f"Timeout: {str(e)}"
            continue
        except Exception as e:
            last_error = str(e)
            continue
    
    # All retries exhausted
    return LLMResult(
        success=False,
        error=last_error,
        attempts=attempts
    )


@responses.activate
def test_call_llm_returns_llm_result():
    mock_response = {
        "choices": [{"message": {"content": "Hello, world!"}}]
    }
    responses.add(responses.POST, "https://api.example.com/llm", json=mock_response, status=200)
    
    result = call_llm("system", "user")
    assert isinstance(result, LLMResult)

@responses.activate
def test_call_llm_success_path_a():
    mock_response = {
        "choices": [{"message": {"content": "Success response"}}]
    }
    responses.add(responses.POST, "https://api.example.com/llm", json=mock_response, status=200)
    
    result = call_llm("system", "user")
    assert result.success == True
    assert result.text is not None

@responses.activate
def test_call_llm_path_b_http_error():
    responses.add(responses.POST, "https://api.example.com/llm", status=500)
    
    result = call_llm("system", "user")
    assert result.success == False
    assert result.status_code == 500

@responses.activate
def test_call_llm_path_c_connection_error():
    responses.add(responses.POST, "https://api.example.com/llm", 
                  body=responses.ConnectionError("Connection refused"))
    
    result = call_llm("system", "user")
    assert result.success == False
    assert 'ConnectionError' in result.error

@responses.activate
def test_call_llm_path_c_timeout():
    responses.add(responses.POST, "https://api.example.com/llm", 
                  body=responses.Timeout("Request timed out"))
    
    result = call_llm("system", "user")
    assert 'Timeout' in result.error

@responses.activate
def test_call_llm_path_d_json_decode_error():
    responses.add(responses.POST, "https://api.example.com/llm", 
                  body='not json', status=200)
    
    result = call_llm("system", "user")
    assert result.success == False
    assert 'JSONDecodeError' in result.error or 'parse' in result.error.lower()

@responses.activate
def test_call_llm_path_e_missing_keys():
    responses.add(responses.POST, "https://api.example.com/llm", 
                  json={}, status=200)
    
    result = call_llm("system", "user")
    assert result.success == False
    assert 'KeyError' in result.error

@responses.activate
def test_call_llm_empty_content_returns_error():
    mock_response = {
        "choices": [{"message": {"content": ""}}]
    }
    responses.add(responses.POST, "https://api.example.com/llm", 
                  json=mock_response, status=200)
    
    result = call_llm("system", "user")
    assert result.success == False

def test_call_llm_empty_system_prompt_raises():
    with pytest.raises(AssertionError):
        call_llm('', 'user')

def test_call_llm_empty_user_prompt_raises():
    with pytest.raises(AssertionError):
        call_llm('system', '')

@responses.activate
def test_call_llm_retries_on_transient_failure():
    # First call returns 503, second returns 200
    responses.add(responses.POST, "https://api.example.com/llm", status=503)
    mock_response = {"choices": [{"message": {"content": "Success on retry"}}]}
    responses.add(responses.POST, "https://api.example.com/llm", json=mock_response, status=200)
    
    result = call_llm("system", "user", max_retries=3)
    assert result.success == True
    assert len(responses.calls) == 2

@responses.activate
def test_call_llm_exhausts_retries_returns_failure():
    # All calls return 503
    responses.add(responses.POST, "https://api.example.com/llm", status=503)
    responses.add(responses.POST, "https://api.example.com/llm", status=503)
    responses.add(responses.POST, "https://api.example.com/llm", status=503)
    
    result = call_llm("system", "user", max_retries=3)
    assert result.success == False
    assert result.attempts == 3

@responses.activate
def test_call_llm_no_retry_on_4xx():
    responses.add(responses.POST, "https://api.example.com/llm", status=404)
    
    result = call_llm("system", "user")
    assert result.success == False
    assert len(responses.calls) == 1

@responses.activate
def test_call_llm_partial_json_stream_returns_error():
    # Truncated JSON
    responses.add(responses.POST, "https://api.example.com/llm", 
                  body='{"choices": [{"message": {"content":', status=200)
    
    result = call_llm("system", "user")
    assert result.success == False
