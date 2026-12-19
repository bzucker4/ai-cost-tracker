# Pricing Tables

All cost calculations use public list prices. These are **estimates only**.

## Current version: `2026-12`

Rates are expressed in **USD per 1 million tokens**.

### Anthropic

| Model | Input | Output | Cache Read | Cache Write |
|-------|-------|--------|------------|-------------|
| claude-sonnet-4 | $3.00 | $15.00 | $0.30 | $3.75 |
| claude-opus-4 | $15.00 | $75.00 | $1.50 | $18.75 |
| claude-haiku-4 | $0.80 | $4.00 | $0.08 | $1.00 |
| claude-3-5-sonnet | $3.00 | $15.00 | $0.30 | $3.75 |
| claude-3-5-haiku | $0.80 | $4.00 | $0.08 | $1.00 |

### OpenAI

| Model | Input | Output | Cache Read |
|-------|-------|--------|------------|
| gpt-4o | $2.50 | $10.00 | $1.25 |
| gpt-4o-mini | $0.15 | $0.60 | $0.075 |
| gpt-4.1 | $2.00 | $8.00 | $0.50 |
| gpt-4.1-mini | $0.40 | $1.60 | $0.10 |
| o1 | $15.00 | $60.00 | $7.50 |
| o3-mini | $1.10 | $4.40 | $0.55 |

### Google

| Model | Input | Output | Cache Read |
|-------|-------|--------|------------|
| gemini-1.5-pro | $1.25 | $5.00 | $0.3125 |
| gemini-1.5-flash | $0.075 | $0.30 | $0.01875 |
| gemini-2.0-flash | $0.10 | $0.40 | $0.025 |
| gemini-2.5-pro | $1.25 | $10.00 | $0.315 |

## Update policy

- Pricing tables are updated when major provider price changes are published.
- The `pricing-version` input lets you pin a known table.
- Always verify against the official provider pricing pages for production budgeting.
- Node (`src/pricing.js`) and Python (`python/pricing.py`) tables are kept in sync.

## Limitations

- Does not account for committed-use discounts, enterprise agreements, or subscription bundles.
- Cache pricing models differ across providers; the Action uses the closest public figures.
- Some models or providers may fall back to default rates if an exact match is not present.
