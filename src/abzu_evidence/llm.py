"""
llm.py — LLM call abstraction.

Version: 0.1.1
CAL v0.3:
  FTT-2 (Machine's Eye): every path through call_llm() is handled — HTTP error,
    JSON decode error, missing keys, and unexpected exception all produce
    a typed LLMResult with success=False and a populated error field.
    The v1.2 version let requests.raise_for_status() propagate uncaught,
    silently breaking the calibration loop in amplify.

FA v4.0:
  FTT-11 (Speech Act / Illocutionary Force):
    call_llm() is a DIRECTIVE — it issues a command to an external system
    (the LLM endpoint) and awaits a response. The illocutionary force is
    "cause the model to generate text". Naming the force matters here:
    it clarifies that call_llm() is not a query (INTERROGATIVE), not
    an assertion (ASSERTIVE), and not a commitment (COMMISSIVE).
    The model may decline, timeout, or hallucinate — all three are handled.

  FTT-12 (Commitment Accountability):
    call_llm() commits to returning an LLMResult in all branches.
    It does NOT commit to the content being valid Python, JSON, or anything else.
    That responsibility belongs to callers (magnify, amplify).

  FTT-13 (Computability Boundary):
    IO-BOUND. Termination is bounded by the `timeout` parameter.
    The LLM generation process is not in-scope for computability analysis —
    we treat it as an oracle. The Minsky certification applies to this module's
    code only: CERTIFIED FINITE (timeout-bounded).
"""

from dataclasses import dataclass
from typing import Optional

import functools
import logging

import requests

from ._validation import require
from .config import Config

logger = logging.getLogger(__name__)

# Sampling settings are part of what a run's evidence must pin (threat model gap K4).
LLM_TEMPERATURE = 0.2
LLM_MAX_TOKENS = 4096


@dataclass(frozen=True)
class LLMResult:
    """
    Typed result from an LLM call.

    FA praxis — abstraction bargain:
      Callers receive either a text string or a structured error.
      The bargain: callers trade raw HTTP access for guaranteed error typing.
      The price: callers cannot inspect response headers or status codes.
    """
    success: bool
    text: Optional[str]
    error: Optional[str] = None
    status_code: Optional[int] = None
    model_reported: Optional[str] = None     # the `model` field the endpoint returned, when it returned one


def _redact(message: str, config: Config) -> str:
    """Remove the API key from text that may be logged or written to a manifest (red-team R-L1)."""
    key = config.llm_api_key
    return message.replace(key, "[REDACTED]") if key else message


def _log_failures(fn):
    """Log (never raise) when a call_llm result is a failure. No traceback is emitted."""
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        result = fn(*args, **kwargs)
        if not result.success:
            logger.error("LLM call failed: %s", result.error)
        return result
    return wrapper


@_log_failures
def call_llm(
    system_prompt: str,
    user_prompt: str,
    config: Optional[Config] = None,
    timeout: int = 60,
) -> LLMResult:
    """
    Issue a DIRECTIVE to the configured LLM endpoint.

    Precondition (CAL FTT-CAL-05):
      system_prompt and user_prompt are non-empty strings.
      config is a valid Config instance (or None, in which case Config.from_env() is used).

    Postcondition:
      Returns an LLMResult. If success=True, text is a non-empty string.
      If success=False, error describes the failure mode.

    CAL FTT-2 Machine's Eye path map:
      Path A: HTTP call succeeds, JSON parses, text extracted → LLMResult(success=True)
      Path B: HTTP error status (4xx/5xx) → LLMResult(success=False, status_code=...)
      Path C: Connection error / timeout → LLMResult(success=False, error="ConnectionError...")
      Path D: JSON decode failure → LLMResult(success=False, error="JSONDecodeError...")
      Path E: Missing keys in response → LLMResult(success=False, error="KeyError...")
      Path F: Any other exception → LLMResult(success=False, error="Unexpected...")
    """
    require(system_prompt, "system_prompt must be non-empty")
    require(user_prompt, "user_prompt must be non-empty")

    if config is None:
        config = Config.from_env()

    headers: dict = {"Content-Type": "application/json"}
    if config.llm_api_key:
        headers["Authorization"] = f"Bearer {config.llm_api_key}"

    payload = {
        "model": config.llm_model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": LLM_TEMPERATURE,
        "max_tokens": LLM_MAX_TOKENS,
    }

    # Path A / B / C / D / E / F — all handled
    try:
        response = requests.post(config.llm_url, json=payload, headers=headers, timeout=timeout)
    except requests.exceptions.Timeout:
        return LLMResult(success=False, text=None, error=f"Timeout after {timeout}s calling {config.llm_url}")
    except requests.exceptions.ConnectionError as e:
        return LLMResult(success=False, text=None, error=_redact(f"ConnectionError: {e}", config))
    except Exception as e:
        return LLMResult(success=False, text=None, error=_redact(f"Unexpected error during HTTP call: {e}", config))

    if not response.ok:
        # Path B
        return LLMResult(
            success=False, text=None,
            error=_redact(f"HTTP {response.status_code}: {response.text[:200]}", config),
            status_code=response.status_code,
        )

    try:
        data = response.json()
        text: str = data["choices"][0]["message"]["content"]
        if not isinstance(text, str):   # red-team R-L2: a non-string content must not reach callers as "text"
            return LLMResult(success=False, text=None,
                             error=f"LLM content is {type(text).__name__}, expected str")
        if not text:
            return LLMResult(success=False, text=None, error="LLM returned empty content")
        reported = data.get("model")
        reported = reported if isinstance(reported, str) and 0 < len(reported) <= 100 else None
        return LLMResult(success=True, text=text, model_reported=reported)
    except (ValueError, KeyError) as e:
        # Path D / E
        return LLMResult(success=False, text=None, error=f"{type(e).__name__}: {e}")
    except Exception as e:
        # Path F
        return LLMResult(success=False, text=None, error=f"Unexpected error parsing response: {e}")
