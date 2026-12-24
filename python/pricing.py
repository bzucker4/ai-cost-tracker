"""
Pricing tables (USD per 1M tokens).
Values are approximate list prices as of late 2026.
Document the source and date in docs/pricing.md.
Treat these as estimates only.
"""

from __future__ import annotations

from datetime import datetime, timezone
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
    version_used: str


PRICING: dict[str, Any] = {
    "2026-12": {
        "anthropic": {
            "claude-fable-5-2": {"input": 8.00, "output": 40.00, "cache_read": 0.20, "cache_write": 10.00},
            "claude-mythos-5-2": {"input": 8.00, "output": 40.00, "cache_read": 0.20, "cache_write": 10.00},
            "claude-fable-5-1": {"input": 10.00, "output": 50.00, "cache_read": 0.25, "cache_write": 12.50},
            "claude-mythos-5-1": {"input": 10.00, "output": 50.00, "cache_read": 0.25, "cache_write": 12.50},
            "claude-fable-5": {"input": 10.00, "output": 50.00, "cache_read": 1.00, "cache_write": 12.50},
            "claude-mythos-5": {"input": 10.00, "output": 50.00, "cache_read": 1.00, "cache_write": 12.50},
            "claude-opus-5-6": {"input": 4.00, "output": 20.00, "cache_read": 0.20, "cache_write": 5.00},
            "claude-opus-5-5": {"input": 4.00, "output": 20.00, "cache_read": 0.20, "cache_write": 5.00},
            "claude-opus-5": {"input": 5.00, "output": 25.00, "cache_read": 0.50, "cache_write": 6.25},
            "claude-opus-4-8": {"input": 5.00, "output": 25.00, "cache_read": 0.50, "cache_write": 6.25},
            "claude-opus-4-7": {"input": 5.00, "output": 25.00, "cache_read": 0.50, "cache_write": 6.25},
            "claude-opus-4-6": {"input": 5.00, "output": 25.00, "cache_read": 0.50, "cache_write": 6.25},
            "claude-opus-4-5": {"input": 5.00, "output": 25.00, "cache_read": 0.50, "cache_write": 6.25},
            "claude-opus-4-5-20251101": {"input": 5.00, "output": 25.00, "cache_read": 0.50, "cache_write": 6.25},
            "claude-opus-4-1": {"input": 15.00, "output": 75.00, "cache_read": 1.50, "cache_write": 18.75},
            "claude-opus-4-1-20250805": {"input": 15.00, "output": 75.00, "cache_read": 1.50, "cache_write": 18.75},
            "claude-opus-4": {"input": 15.00, "output": 75.00, "cache_read": 1.50, "cache_write": 18.75},
            "claude-opus-4-20250514": {"input": 15.00, "output": 75.00, "cache_read": 1.50, "cache_write": 18.75},
            "claude-sonnet-5-6": {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write": 2.50},
            "claude-sonnet-5-5": {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write": 2.50},
            "claude-sonnet-5": {"input": 2.00, "output": 10.00, "cache_read": 0.20, "cache_write": 2.50},
            "claude-sonnet-4-6": {"input": 3.00, "output": 15.00, "cache_read": 0.30, "cache_write": 3.75},
            "claude-sonnet-4-5": {"input": 3.00, "output": 15.00, "cache_read": 0.30, "cache_write": 3.75},
            "claude-sonnet-4-5-20250929": {"input": 3.00, "output": 15.00, "cache_read": 0.30, "cache_write": 3.75},
            "claude-sonnet-4": {"input": 3.00, "output": 15.00, "cache_read": 0.30, "cache_write": 3.75},
            "claude-sonnet-4-20250514": {"input": 3.00, "output": 15.00, "cache_read": 0.30, "cache_write": 3.75},
            "claude-haiku-5-5": {"input": 0.10, "output": 0.50, "cache_read": 0.01, "cache_write": 0.125},
            "claude-haiku-4-5": {"input": 1.00, "output": 5.00, "cache_read": 0.10, "cache_write": 1.25},
            "claude-haiku-4-5-20251001": {"input": 1.00, "output": 5.00, "cache_read": 0.10, "cache_write": 1.25},
            "default": {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write": 2.50},
        },
        "openai": {
            "gpt-6.3-astra": {"input": 8.00, "output": 40.00, "cache_read": 0.40, "cache_write": 10.00},
            "gpt-6-astra": {"input": 10.00, "output": 50.00, "cache_read": 1.00, "cache_write": 12.50},
            "gpt-6.2-sol": {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write": 2.50},
            "gpt-6.1-sol": {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write": 2.50},
            "gpt-6-sol": {"input": 2.00, "output": 10.00, "cache_read": 0.20, "cache_write": 2.50},
            "gpt-6.1-terra": {"input": 1.00, "output": 5.00, "cache_read": 0.05, "cache_write": 1.25},
            "gpt-6-luna": {"input": 0.10, "output": 0.50, "cache_read": 0.01, "cache_write": 0.125},
            "gpt-5.6": {"input": 5.00, "output": 30.00, "cache_read": 0.50, "cache_write": 6.25},
            "gpt-5.6-sol": {"input": 5.00, "output": 30.00, "cache_read": 0.50, "cache_write": 6.25},
            "gpt-5.6-terra": {"input": 2.00, "output": 12.00, "cache_read": 0.20, "cache_write": 2.50},
            "gpt-5.6-luna": {"input": 0.20, "output": 1.20, "cache_read": 0.02, "cache_write": 0.25},
            "gpt-5.5": {"input": 5.00, "output": 30.00, "cache_read": 0.50, "cache_write": 0.00},
            "gpt-5.5-2026-04-23": {"input": 5.00, "output": 30.00, "cache_read": 0.50, "cache_write": 0.00},
            "gpt-5.4": {"input": 2.50, "output": 15.00, "cache_read": 0.25, "cache_write": 0.00},
            "gpt-5.4-mini": {"input": 0.75, "output": 4.50, "cache_read": 0.075, "cache_write": 0.00},
            "gpt-5.4-mini-2026-03-17": {"input": 0.75, "output": 4.50, "cache_read": 0.075, "cache_write": 0.00},
            "gpt-5.2": {"input": 1.75, "output": 14.00, "cache_read": 0.175, "cache_write": 0.00},
            "gpt-5.2-2025-12-11": {"input": 1.75, "output": 14.00, "cache_read": 0.175, "cache_write": 0.00},
            "gpt-5.1": {"input": 1.25, "output": 10.00, "cache_read": 0.125, "cache_write": 0.00},
            "gpt-5.1-2025-11-13": {"input": 1.25, "output": 10.00, "cache_read": 0.125, "cache_write": 0.00},
            "gpt-4.1": {"input": 2.00, "output": 8.00, "cache_read": 0.50, "cache_write": 0.00},
            "gpt-4.1-2025-04-14": {"input": 2.00, "output": 8.00, "cache_read": 0.50, "cache_write": 0.00},
            "gpt-4.1-mini": {"input": 0.40, "output": 1.60, "cache_read": 0.10, "cache_write": 0.00},
            "gpt-4.1-mini-2025-04-14": {"input": 0.40, "output": 1.60, "cache_read": 0.10, "cache_write": 0.00},
            "gpt-4o": {"input": 2.50, "output": 10.00, "cache_read": 1.25, "cache_write": 0.00},
            "gpt-4o-2024-08-06": {"input": 2.50, "output": 10.00, "cache_read": 1.25, "cache_write": 0.00},
            "gpt-4o-2024-11-20": {"input": 2.50, "output": 10.00, "cache_read": 1.25, "cache_write": 0.00},
            "gpt-4o-mini": {"input": 0.15, "output": 0.60, "cache_read": 0.075, "cache_write": 0.00},
            "gpt-4o-mini-2024-07-18": {"input": 0.15, "output": 0.60, "cache_read": 0.075, "cache_write": 0.00},
            "default": {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write": 2.50},
        },
        "google": {
            "gemini-4-carbon": {"input": 4.00, "output": 20.00, "cache_read": 0.20, "cache_write": 0.00},
            "gemini-4-neon": {"input": 3.00, "output": 15.00, "cache_read": 0.15, "cache_write": 0.00},
            "gemini-4-hydrogen": {"input": 1.50, "output": 7.50, "cache_read": 0.075, "cache_write": 0.00},
            "gemini-helium": {"input": 1.50, "output": 7.50, "cache_read": 0.075, "cache_write": 0.00},
            "gemini-3.8-flash": {"input": 0.75, "output": 3.75, "cache_read": 0.075, "cache_write": 0.00},
            "gemini-3.6-flash": {"input": 0.75, "output": 3.75, "cache_read": 0.075, "cache_write": 0.00},
            "gemini-3.5-flash-lite": {"input": 0.30, "output": 2.50, "cache_read": 0.03, "cache_write": 0.00},
            "gemini-3.1-pro-preview": {"input": 2.00, "output": 12.00, "cache_read": 0.20, "cache_write": 0.00},
            "gemini-3.1-flash-lite": {"input": 0.25, "output": 1.50, "cache_read": 0.025, "cache_write": 0.00},
            "gemini-3-flash-preview": {"input": 0.50, "output": 3.00, "cache_read": 0.05, "cache_write": 0.00},
            "gemini-2.5-pro": {"input": 1.25, "output": 10.00, "cache_read": 0.125, "cache_write": 0.00},
            "gemini-2.5-flash-lite": {"input": 0.10, "output": 0.40, "cache_read": 0.01, "cache_write": 0.00},
            "default": {"input": 1.50, "output": 7.50, "cache_read": 0.075, "cache_write": 0.00},
        },
        "other": {
            "default": {"input": 3.00, "output": 15.00, "cache_read": 0.30, "cache_write": 3.75},
        },
    }
}

# 2027-01: same as 2026-12 except for Google.
# Gemini 3.6/3.8 Flash rates double on 2027-01-01; Gemini 4 cache writes are billed from 2027-01-12.
PRICING["2027-01"] = {
    **PRICING["2026-12"],
    "google": {
        **PRICING["2026-12"]["google"],
        "gemini-4-carbon": {"input": 4.00, "output": 20.00, "cache_read": 0.20, "cache_write": 5.00},
        "gemini-4-neon": {"input": 3.00, "output": 15.00, "cache_read": 0.15, "cache_write": 3.75},
        "gemini-4-hydrogen": {"input": 1.50, "output": 7.50, "cache_read": 0.075, "cache_write": 1.875},
        "gemini-3.8-flash": {"input": 1.50, "output": 7.50, "cache_read": 0.15, "cache_write": 0.00},
        "gemini-3.6-flash": {"input": 1.50, "output": 7.50, "cache_read": 0.15, "cache_write": 0.00},
    },
}


def resolve_version(pinned: str = "", now: datetime | None = None) -> str:
    """
    Pick the pricing table: the pinned version if it exists, otherwise the
    newest table already in effect on the given date (UTC).
    """
    if pinned in PRICING:
        return pinned
    month = (now or datetime.now(timezone.utc)).strftime("%Y-%m")
    versions = sorted(PRICING)
    return max((v for v in versions if v <= month), default=versions[0])


def calculate_cost(
    *,
    provider: str = "anthropic",
    model: str = "claude-sonnet-5-6",
    input_tokens: int = 0,
    output_tokens: int = 0,
    cache_read_tokens: int = 0,
    cache_write_tokens: int = 0,
    pricing_version: str = "",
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
        Key into the ``PRICING`` table. Empty or unknown picks the table by date.

    Returns
    -------
    CostResult
        ``cost`` (float, USD), ``rate`` (the rate dict used), and
        ``model_used`` (the model name or a fallback indicator).
    """
    version_used = resolve_version(pricing_version)
    version_table = PRICING[version_used]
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
        "version_used": version_used,
    }
