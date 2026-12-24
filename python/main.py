#!/usr/bin/env python3
"""
AI Cost Tracker – Python implementation
GitHub Action entry point.

Robust error handling is applied to:
- Input parsing and type conversion
- Token file reading and JSON/JSONL parsing
- Cost calculation
- Job summary and output writing
- GitHub API calls for PR comments
- Budget evaluation
"""

from __future__ import annotations

import json
import os
import sys
import traceback
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, TypedDict

try:
    from pricing import CostResult, calculate_cost
except ImportError as exc:
    print(f"::error::Failed to import pricing module: {exc}")
    sys.exit(1)


class TokenCounts(TypedDict):
    """Normalised token counts extracted from inputs or a token file."""

    input_tokens: int
    output_tokens: int
    cache_read_tokens: int
    cache_write_tokens: int


# ---------------------------------------------------------------------------
# Logging helpers
# ---------------------------------------------------------------------------

def log_info(msg: str) -> None:
    """Emit an informational message to stdout (visible in the Actions log)."""
    print(msg, flush=True)


def log_warning(msg: str) -> None:
    """Emit a GitHub Actions warning annotation."""
    print(f"::warning::{msg}", flush=True)


def log_error(msg: str) -> None:
    """Emit a GitHub Actions error annotation."""
    print(f"::error::{msg}", flush=True)


def log_debug(msg: str) -> None:
    """Emit a GitHub Actions debug message (shown only when debug logging is enabled)."""
    print(f"::debug::{msg}", flush=True)


# ---------------------------------------------------------------------------
# GitHub Actions I/O helpers
# ---------------------------------------------------------------------------

def get_input(name: str, default: str = "") -> str:
    """
    Read a GitHub Actions input from the corresponding environment variable.

    GitHub exposes inputs as ``INPUT_<NAME>`` where hyphens are converted to
    underscores and the name is upper-cased. Returns *default* when the
    variable is unset. Leading/trailing whitespace is stripped.
    """
    env_name = "INPUT_" + name.upper().replace("-", "_")
    value = os.environ.get(env_name)
    if value is None:
        return default
    return value.strip()


def set_output(name: str, value: str) -> None:
    """
    Write a value to the GitHub Actions output file.

    Supports both single-line and multi-line values. Multi-line values use the
    official delimiter syntax so downstream steps can consume them correctly.
    Failures are logged as warnings and do not raise.
    """
    output_file = os.environ.get("GITHUB_OUTPUT")
    if not output_file:
        # Fallback for older runners or local testing
        print(f"::set-output name={name}::{value}")
        return

    try:
        with open(output_file, "a", encoding="utf-8") as f:
            if "\n" in value:
                # Multi-line output delimiter syntax
                delimiter = f"ghadelim_{name}"
                f.write(f"{name}<<{delimiter}\n")
                f.write(value)
                if not value.endswith("\n"):
                    f.write("\n")
                f.write(f"{delimiter}\n")
            else:
                f.write(f"{name}={value}\n")
    except OSError as exc:
        log_warning(f"Could not write output '{name}': {exc}")


def append_job_summary(markdown: str) -> None:
    """
    Append Markdown content to the workflow job summary.

    When ``GITHUB_STEP_SUMMARY`` is unavailable (e.g. local runs), the content
    is printed to stdout instead. I/O errors are logged as warnings.
    """
    summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary_file:
        print(markdown)
        return

    try:
        with open(summary_file, "a", encoding="utf-8") as f:
            f.write(markdown)
            if not markdown.endswith("\n"):
                f.write("\n")
    except OSError as exc:
        log_warning(f"Could not write job summary: {exc}")
        print(markdown)


def safe_int(value: str | None, field_name: str, default: int = 0) -> int:
    """
    Convert *value* to a non-negative integer.

    Accepts numeric strings that may contain commas. Negative numbers are
    clamped to zero with a warning. On conversion failure a warning is logged
    and *default* is returned.
    """
    if value is None or value == "":
        return default
    try:
        result = int(str(value).replace(",", "").strip())
        if result < 0:
            log_warning(f"{field_name} is negative ({result}); treating as 0")
            return 0
        return result
    except (TypeError, ValueError):
        log_warning(f"Invalid integer for {field_name}: {value!r}; using {default}")
        return default


def safe_float(value: str | None, field_name: str) -> float | None:
    """
    Convert *value* to a float.

    Returns ``None`` (and logs a warning) when conversion fails or when
    *value* is empty. Commas are stripped before parsing.
    """
    if value is None or value == "":
        return None
    try:
        return float(str(value).replace(",", "").strip())
    except (TypeError, ValueError):
        log_warning(f"Invalid number for {field_name}: {value!r}")
        return None


# ---------------------------------------------------------------------------
# Token data helpers
# ---------------------------------------------------------------------------

def _coerce_int(value: Any) -> int:
    """
    Best-effort conversion of an arbitrary value to a non-negative integer.

    Accepts ints, floats, and numeric strings (including those with a
    fractional part such as ``"123.0"``). Returns 0 for ``None`` or any
    value that cannot be converted.
    """
    if value is None:
        return 0
    try:
        n = int(float(value))  # handles "123.0" style values
        return max(0, n)
    except (TypeError, ValueError):
        return 0


def normalize_token_data(obj: dict[str, Any] | Any) -> TokenCounts:
    """
    Extract token counts from a loosely-structured dictionary.

    Recognises common key aliases used by different providers and agent
    frameworks (``input_tokens``, ``prompt_tokens``, ``cache_read``, etc.).
    Missing or invalid fields default to 0. Non-dict inputs yield a zeroed
    result.
    """
    empty: TokenCounts = {
        "input_tokens": 0,
        "output_tokens": 0,
        "cache_read_tokens": 0,
        "cache_write_tokens": 0,
    }
    if not isinstance(obj, dict):
        return empty

    return {
        "input_tokens": _coerce_int(
            obj.get("input_tokens")
            or obj.get("inputTokens")
            or obj.get("prompt_tokens")
            or 0
        ),
        "output_tokens": _coerce_int(
            obj.get("output_tokens")
            or obj.get("outputTokens")
            or obj.get("completion_tokens")
            or 0
        ),
        "cache_read_tokens": _coerce_int(
            obj.get("cache_read_tokens")
            or obj.get("cacheReadTokens")
            or obj.get("cache_read")
            or 0
        ),
        "cache_write_tokens": _coerce_int(
            obj.get("cache_write_tokens")
            or obj.get("cacheWriteTokens")
            or obj.get("cache_write")
            or 0
        ),
    }


def parse_token_file(file_path: str) -> TokenCounts | None:
    """
    Parse a JSON or JSONL file containing token-usage records.

    Supported formats
    -----------------
    * Single JSON object
    * JSON array of objects (aggregated)
    * JSONL (one object per line, aggregated)

    Returns a normalised token dictionary on success, or ``None`` when the
    file is missing, unreadable, empty, or contains no valid records.
    All error conditions are logged; the function itself does not raise.
    """
    path = Path(file_path)

    if not path.exists():
        log_error(f"token-file does not exist: {file_path}")
        return None

    if not path.is_file():
        log_error(f"token-file is not a regular file: {file_path}")
        return None

    try:
        content = path.read_text(encoding="utf-8").strip()
    except UnicodeDecodeError as exc:
        log_error(f"token-file is not valid UTF-8: {exc}")
        return None
    except OSError as exc:
        log_error(f"Could not read token-file: {exc}")
        return None

    if not content:
        log_warning(f"token-file is empty: {file_path}")
        return None

    # Try single JSON object first
    try:
        data = json.loads(content)
        if isinstance(data, dict):
            return normalize_token_data(data)
        if isinstance(data, list):
            # Accept a list of records and aggregate
            totals: TokenCounts = {
                "input_tokens": 0,
                "output_tokens": 0,
                "cache_read_tokens": 0,
                "cache_write_tokens": 0,
            }
            for item in data:
                if isinstance(item, dict):
                    n = normalize_token_data(item)
                    totals["input_tokens"] += n["input_tokens"]
                    totals["output_tokens"] += n["output_tokens"]
                    totals["cache_read_tokens"] += n["cache_read_tokens"]
                    totals["cache_write_tokens"] += n["cache_write_tokens"]
            return totals
        log_warning("token-file JSON root is neither object nor array; ignoring")
        return None
    except json.JSONDecodeError:
        pass  # Fall through to JSONL

    # JSONL – aggregate line by line
    input_t = output_t = cache_r = cache_w = 0
    valid_lines = 0
    for lineno, line in enumerate(content.splitlines(), start=1):
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
            if not isinstance(obj, dict):
                log_debug(f"token-file line {lineno}: not a JSON object, skipped")
                continue
            n = normalize_token_data(obj)
            input_t += n["input_tokens"]
            output_t += n["output_tokens"]
            cache_r += n["cache_read_tokens"]
            cache_w += n["cache_write_tokens"]
            valid_lines += 1
        except json.JSONDecodeError as exc:
            log_debug(f"token-file line {lineno}: invalid JSON ({exc}), skipped")
            continue

    if valid_lines == 0:
        log_error(f"token-file contained no valid JSON objects: {file_path}")
        return None

    log_info(f"Parsed {valid_lines} record(s) from token-file")
    result: TokenCounts = {
        "input_tokens": input_t,
        "output_tokens": output_t,
        "cache_read_tokens": cache_r,
        "cache_write_tokens": cache_w,
    }
    return result


# ---------------------------------------------------------------------------
# GitHub API helper
# ---------------------------------------------------------------------------

def github_request(
    method: str,
    url: str,
    token: str,
    body: dict[str, Any] | None = None,
    timeout: int = 30,
) -> dict[str, Any] | list[Any] | None:
    """
    Perform a GitHub REST API request using only the standard library.

    Parameters
    ----------
    method:
        HTTP method (``GET``, ``POST``, ``PATCH``, …).
    url:
        Fully-qualified API URL.
    token:
        Bearer token (typically ``GITHUB_TOKEN``).
    body:
        Optional JSON-serialisable request body.
    timeout:
        Socket timeout in seconds.

    Returns
    -------
    Parsed JSON (dict or list) on success, or ``None`` on any failure.
    Errors are logged as warnings; the function never raises.
    """
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "ai-cost-tracker-python/1.0",
    }
    data = None
    if body is not None:
        try:
            data = json.dumps(body).encode("utf-8")
        except (TypeError, ValueError) as exc:
            log_warning(f"Could not serialise request body: {exc}")
            return None
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
            if not raw:
                return None
            return json.loads(raw)
    except urllib.error.HTTPError as e:
        try:
            error_body = e.read().decode("utf-8", errors="replace")
        except Exception:
            error_body = ""
        log_warning(
            f"GitHub API {method} {url} failed: HTTP {e.code} {e.reason}. "
            f"Body: {error_body[:300]}"
        )
        return None
    except urllib.error.URLError as e:
        log_warning(f"GitHub API network error: {e.reason}")
        return None
    except TimeoutError:
        log_warning(f"GitHub API request timed out after {timeout}s")
        return None
    except json.JSONDecodeError as e:
        log_warning(f"GitHub API returned invalid JSON: {e}")
        return None
    except Exception as e:
        log_warning(f"Unexpected GitHub API error: {type(e).__name__}: {e}")
        return None


def post_or_update_pr_comment(summary_md: str) -> None:
    """
    Create or update a pull-request comment containing the cost summary.

    Looks for an existing comment that contains a well-known HTML marker and
    updates it in place to avoid comment spam. When no such comment exists a
    new one is created. The function is intentionally non-fatal: any missing
    context (token, event payload, PR number) or API failure results in a
    warning and an early return.
    """
    token = os.environ.get("GITHUB_TOKEN") or get_input("github-token")
    if not token:
        log_warning("post-pr-comment is true but no GITHUB_TOKEN available. Skipping.")
        return

    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path:
        log_info("GITHUB_EVENT_PATH not set – skipping PR comment.")
        return

    event_file = Path(event_path)
    if not event_file.is_file():
        log_warning(f"Event payload file not found: {event_path}")
        return

    try:
        with open(event_file, encoding="utf-8") as f:
            event = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        log_warning(f"Could not read event payload: {exc}")
        return

    pr = event.get("pull_request")
    if not pr or not isinstance(pr, dict):
        log_info("Not a pull_request event – skipping PR comment.")
        return

    repo = os.environ.get("GITHUB_REPOSITORY", "")
    if "/" not in repo:
        log_warning("GITHUB_REPOSITORY is missing or malformed.")
        return

    owner, repo_name = repo.split("/", 1)
    try:
        issue_number = int(pr["number"])
    except (KeyError, TypeError, ValueError):
        log_warning("Could not determine pull request number.")
        return

    marker = "<!-- ai-cost-tracker-comment -->"
    body = f"{marker}\n{summary_md}"

    comments_url = (
        f"https://api.github.com/repos/{owner}/{repo_name}/issues/{issue_number}/comments"
    )
    comments = github_request("GET", comments_url, token) or []

    existing_id = None
    if isinstance(comments, list):
        for c in comments:
            if isinstance(c, dict) and marker in (c.get("body") or ""):
                existing_id = c.get("id")
                break

    if existing_id is not None:
        update_url = (
            f"https://api.github.com/repos/{owner}/{repo_name}/issues/comments/{existing_id}"
        )
        result = github_request("PATCH", update_url, token, {"body": body})
        if result is not None:
            log_info("Updated existing PR cost comment.")
        else:
            log_warning("Failed to update existing PR cost comment.")
    else:
        result = github_request("POST", comments_url, token, {"body": body})
        if result is not None:
            log_info("Created new PR cost comment.")
        else:
            log_warning("Failed to create PR cost comment.")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    """
    Entry point for the AI Cost Tracker Action.

    Reads inputs, optionally loads a token file, calculates estimated cost,
    writes a job summary and Action outputs, optionally posts a PR comment,
    and enforces an optional budget policy.

    Returns
    -------
    int
        Process exit code: ``0`` on success (or non-fatal budget warning),
        ``1`` on configuration errors or when the budget policy is set to
        ``fail`` and the budget is exceeded.
    """
    try:
        # --- Read and validate inputs ---
        input_tokens = safe_int(get_input("input-tokens", "0"), "input-tokens")
        output_tokens = safe_int(get_input("output-tokens", "0"), "output-tokens")
        cache_read_tokens = safe_int(
            get_input("cache-read-tokens", "0"), "cache-read-tokens"
        )
        cache_write_tokens = safe_int(
            get_input("cache-write-tokens", "0"), "cache-write-tokens"
        )

        provider = (get_input("provider", "anthropic") or "anthropic").lower()
        model = get_input("model", "claude-sonnet-5-6") or "claude-sonnet-5-6"
        budget_raw = get_input("budget-usd")
        on_budget_exceeded = (
            get_input("on-budget-exceeded", "warn") or "warn"
        ).lower()
        post_pr_comment = (
            get_input("post-pr-comment", "false") or "false"
        ).lower() in ("true", "1", "yes")
        token_file = get_input("token-file")
        pricing_version = get_input("pricing-version")

        if on_budget_exceeded not in ("warn", "fail"):
            log_warning(
                f"Unknown on-budget-exceeded value {on_budget_exceeded!r}; defaulting to 'warn'"
            )
            on_budget_exceeded = "warn"

        # --- Token file override ---
        if token_file:
            parsed = parse_token_file(token_file)
            if parsed is None:
                # parse_token_file already logged the reason
                return 1
            input_tokens = parsed["input_tokens"]
            output_tokens = parsed["output_tokens"]
            cache_read_tokens = parsed["cache_read_tokens"]
            cache_write_tokens = parsed["cache_write_tokens"]
            log_info(f"Loaded tokens from {token_file}")

        total_tokens = (
            input_tokens + output_tokens + cache_read_tokens + cache_write_tokens
        )

        if total_tokens == 0:
            log_warning(
                "All token counts are zero. "
                "Check that inputs or token-file contain expected values."
            )

        # --- Calculate cost ---
        try:
            result: CostResult = calculate_cost(
                provider=provider,
                model=model,
                input_tokens=input_tokens,
                output_tokens=output_tokens,
                cache_read_tokens=cache_read_tokens,
                cache_write_tokens=cache_write_tokens,
                pricing_version=pricing_version,
            )
        except Exception as exc:
            log_error(f"Cost calculation failed: {exc}")
            return 1

        version_used = result["version_used"]
        if pricing_version and pricing_version != version_used:
            log_warning(f"Unknown pricing-version {pricing_version!r}; using {version_used}")

        cost = result["cost"]
        model_used = result["model_used"]
        cost_str = f"{cost:.4f}"

        budget = safe_float(budget_raw, "budget-usd") if budget_raw else None
        over_budget = bool(budget is not None and cost > budget)

        # --- Build summary ---
        lines = [
            "### AI Cost Tracker Summary",
            "",
            "| Metric | Value |",
            "| ------ | ----- |",
            f"| Provider | {provider} |",
            f"| Model | {model_used} |",
            f"| Input tokens | {input_tokens:,} |",
            f"| Output tokens | {output_tokens:,} |",
            f"| Cache read tokens | {cache_read_tokens:,} |",
            f"| Cache write tokens | {cache_write_tokens:,} |",
            f"| **Total tokens** | **{total_tokens:,}** |",
            f"| **Estimated cost** | **${cost_str}** |",
        ]

        if budget is not None:
            lines.append(f"| Budget | ${budget:.4f} |")
            lines.append(f"| Over budget | {'**YES**' if over_budget else 'No'} |")

        lines.append("")
        lines.append(
            "> Estimates use public list prices and may differ from your negotiated rates."
        )
        lines.append(f"> Pricing table version: {version_used}")

        summary_md = "\n".join(lines)

        # Job summary (non-fatal on failure)
        append_job_summary(summary_md)

        # Outputs
        set_output("estimated-cost-usd", cost_str)
        set_output("total-tokens", str(total_tokens))
        set_output("over-budget", "true" if over_budget else "false")
        set_output("summary-markdown", summary_md)

        log_info(f"Estimated cost: ${cost_str} | Total tokens: {total_tokens}")

        # Optional PR comment (non-fatal)
        if post_pr_comment:
            try:
                post_or_update_pr_comment(summary_md)
            except Exception as exc:
                log_warning(f"PR comment step failed unexpectedly: {exc}")

        # Budget enforcement
        if over_budget:
            msg = f"Estimated cost ${cost_str} exceeds budget of ${budget:.4f}"
            if on_budget_exceeded == "fail":
                log_error(msg)
                return 1
            log_warning(msg)

        return 0

    except Exception as exc:
        log_error(f"Unhandled error: {type(exc).__name__}: {exc}")
        log_debug(traceback.format_exc())
        return 1


if __name__ == "__main__":
    sys.exit(main())
