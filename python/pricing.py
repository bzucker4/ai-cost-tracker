"""
Pricing tables (USD per 1M tokens).
Values are approximate list prices as of late 2026.
Document the source and date in docs/pricing.md.
Treat these as estimates only.
"""

from __future__ import annotations

from typing import Any, TypedDict


class RateDict(TypedDict, total=False):
    """Per-model pricing rates in USD per 1M tokens."""

    input: float
    output: float
    cache_read: float
    cache_write: float


class CostResult(TypedDict):
    """Return value of :func:`calculate_cost`."""

    cost: float
    rate: RateDict
    model_used: str


PRICING: dict[str, Any] = {
    "2026-12": {
        "anthropic": {
            "claude-sonnet-4": {
                "input": 3.00,
                "output": 15.00,
                "cache_read": 0.30,
                "cache_write": 3.75,
            },
            "claude-opus-4": {
                "input": 15.00,
                "output": 75.00,
                "cache_read": 1.50,
                "cache_write": 18.75,
            },
            "claude-haiku-4": {
                "input": 0.80,
                "output": 4.00,
                "cache_read": 0.08,
                "cache_write": 1.00,
            },
            "claude-3-5-sonnet": {
                "input": 3.00,
                "output": 15.00,
                "cache_read": 0.30,
                "cache_write": 3.75,
            },
            "claude-3-5-haiku": {
                "input": 0.80,
                "output": 4.00,
                "cache_read": 0.08,
                "cache_write": 1.00,
            },
            "default": {
                "input": 3.00,
                "output": 15.00,
                "cache_read": 0.30,
                "cache_write": 3.75,
            },
        },
        "openai": {
            "gpt-4o": {
                "input": 2.50,
                "output": 10.00,
                "cache_read": 1.25,
                "cache_write": 0.0,
            },
            "gpt-4o-mini": {
                "input": 0.15,
                "output": 0.60,
                "cache_read": 0.075,
                "cache_write": 0.0,
            },
            "gpt-4.1": {
                "input": 2.00,
                "output": 8.00,
                "cache_read": 0.50,
                "cache_write": 0.0,
            },
            "gpt-4.1-mini": {
                "input": 0.40,
                "output": 1.60,
                "cache_read": 0.10,
                "cache_write": 0.0,
            },
            "o1": {
                "input": 15.00,
                "output": 60.00,
                "cache_read": 7.50,
                "cache_write": 0.0,
            },
            "o3-mini": {
                "input": 1.10,
                "output": 4.40,
                "cache_read": 0.55,
                "cache_write": 0.0,
            },
            "default": {
                "input": 2.50,
                "output": 10.00,
                "cache_read": 1.25,
                "cache_write": 0.0,
            },
        },
        "google": {
            "gemini-1.5-pro": {
                "input": 1.25,
                "output": 5.00,
                "cache_read": 0.3125,
                "cache_write": 0.0,
            },
            "gemini-1.5-flash": {
                "input": 0.075,
                "output": 0.30,
                "cache_read": 0.01875,
                "cache_write": 0.0,
            },
            "gemini-2.0-flash": {
                "input": 0.10,
                "output": 0.40,
                "cache_read": 0.025,
                "cache_write": 0.0,
            },
            "gemini-2.5-pro": {
                "input": 1.25,
                "output": 10.00,
                "cache_read": 0.315,
                "cache_write": 0.0,
            },
            "default": {
                "input": 1.25,
                "output": 5.00,
                "cache_read": 0.3125,
                "cache_write": 0.0,
            },
        },
        "other": {
            "default": {
                "input": 3.00,
                "output": 15.00,
                "cache_read": 0.30,
                "cache_write": 3.75,
            },
        },
    }
}


def calculate_cost(
    *,
    provider: str = "anthropic",
    model: str = "claude-sonnet-4",
    input_tokens: int = 0,
    output_tokens: int = 0,
    cache_read_tokens: int = 0,
    cache_write_tokens: int = 0,
    pricing_version: str = "2026-12",
) -> CostResult:
    """
    Estimate cost in USD from token counts and a versioned pricing table.

    Parameters
    ----------
    provider:
        Provider key (``anthropic``, ``openai``, ``google``, or ``other``).
    model:
        Model identifier. Unknown models fall back to the provider default rates.
    input_tokens, output_tokens, cache_read_tokens, cache_write_tokens:
        Token counts (non-negative integers).
    pricing_version:
        Key into the ``PRICING`` table (currently ``"2026-12"``).

    Returns
    -------
    CostResult
        ``cost`` (float, USD), ``rate`` (the rate dict used), and
        ``model_used`` (the model name or a fallback indicator).
    """
    version_table = PRICING.get(pricing_version) or PRICING["2026-12"]
    provider_key = provider.lower()
    provider_table = version_table.get(provider_key) or version_table["other"]
    rates: RateDict = provider_table.get(model) or provider_table["default"]
    model_used = model if model in provider_table else f"{model} (fallback rates)"

    cost = (
        (input_tokens / 1_000_000) * rates["input"]
        + (output_tokens / 1_000_000) * rates["output"]
        + (cache_read_tokens / 1_000_000) * rates.get("cache_read", 0.0)
        + (cache_write_tokens / 1_000_000) * rates.get("cache_write", 0.0)
    )

    return {
        "cost": round(cost, 6),
        "rate": rates,
        "model_used": model_used,
    }
