# Pricing Tables

All cost calculations use public list prices. These are **estimates only**.

## Versions

The Action uses the newest table in effect on the run date (UTC). Set `pricing-version` to pin one.

- `2026-12`: the tables below.
- `2027-01`: the same, with these Google changes:

| Model | Input | Output | Cache read | Cache write |
|-------|-------|--------|------------|-------------|
| gemini-3.8-flash, gemini-3.6-flash | $1.50 | $7.50 | $0.15 | n/a |
| gemini-4-carbon | $4.00 | $20.00 | $0.20 | $5.00 |
| gemini-4-neon | $3.00 | $15.00 | $0.15 | $3.75 |
| gemini-4-hydrogen | $1.50 | $7.50 | $0.075 | $1.875 |

Google starts billing Gemini 4 cache writes on 2027-01-12.

## Rates for `2026-12`

Rates are expressed in **USD per 1 million tokens**, checked on 2026-12-24 against:

- https://platform.claude.com/docs/en/about-claude/pricing
- https://developers.openai.com/api/docs/pricing
- https://aistudio.google.com/docs/pricing

### Anthropic

| Model | Input | Output | Cache read | Cache write |
|-------|-------|--------|------------|-------------|
| claude-fable-5-2, claude-mythos-5-2 | $8.00 | $40.00 | $0.20 | $10.00 |
| claude-fable-5-1, claude-mythos-5-1 | $10.00 | $50.00 | $0.25 | $12.50 |
| claude-fable-5, claude-mythos-5 | $10.00 | $50.00 | $1.00 | $12.50 |
| claude-opus-5-6, claude-opus-5-5 | $4.00 | $20.00 | $0.20 | $5.00 |
| claude-opus-5, claude-opus-4-8, claude-opus-4-7, claude-opus-4-6, claude-opus-4-5, claude-opus-4-5-20251101 | $5.00 | $25.00 | $0.50 | $6.25 |
| claude-opus-4-1, claude-opus-4-1-20250805, claude-opus-4, claude-opus-4-20250514 | $15.00 | $75.00 | $1.50 | $18.75 |
| claude-sonnet-5-6, claude-sonnet-5-5 | $2.00 | $10.00 | $0.10 | $2.50 |
| claude-sonnet-5 | $2.00 | $10.00 | $0.20 | $2.50 |
| claude-sonnet-4-6, claude-sonnet-4-5, claude-sonnet-4-5-20250929, claude-sonnet-4, claude-sonnet-4-20250514 | $3.00 | $15.00 | $0.30 | $3.75 |
| claude-haiku-5-5 | $0.10 | $0.50 | $0.01 | $0.125 |
| claude-haiku-4-5, claude-haiku-4-5-20251001 | $1.00 | $5.00 | $0.10 | $1.25 |
| *any other model (fallback)* | $2.00 | $10.00 | $0.10 | $2.50 |

### OpenAI

| Model | Input | Output | Cache read | Cache write |
|-------|-------|--------|------------|-------------|
| gpt-6.3-astra | $8.00 | $40.00 | $0.40 | $10.00 |
| gpt-6-astra | $10.00 | $50.00 | $1.00 | $12.50 |
| gpt-6.2-sol, gpt-6.1-sol | $2.00 | $10.00 | $0.10 | $2.50 |
| gpt-6-sol | $2.00 | $10.00 | $0.20 | $2.50 |
| gpt-6.1-terra | $1.00 | $5.00 | $0.05 | $1.25 |
| gpt-6-luna | $0.10 | $0.50 | $0.01 | $0.125 |
| gpt-5.6, gpt-5.6-sol | $5.00 | $30.00 | $0.50 | $6.25 |
| gpt-5.6-terra | $2.00 | $12.00 | $0.20 | $2.50 |
| gpt-5.6-luna | $0.20 | $1.20 | $0.02 | $0.25 |
| gpt-5.5, gpt-5.5-2026-04-23 | $5.00 | $30.00 | $0.50 | n/a |
| gpt-5.4 | $2.50 | $15.00 | $0.25 | n/a |
| gpt-5.4-mini, gpt-5.4-mini-2026-03-17 | $0.75 | $4.50 | $0.075 | n/a |
| gpt-5.2, gpt-5.2-2025-12-11 | $1.75 | $14.00 | $0.175 | n/a |
| gpt-5.1, gpt-5.1-2025-11-13 | $1.25 | $10.00 | $0.125 | n/a |
| gpt-4.1, gpt-4.1-2025-04-14 | $2.00 | $8.00 | $0.50 | n/a |
| gpt-4.1-mini, gpt-4.1-mini-2025-04-14 | $0.40 | $1.60 | $0.10 | n/a |
| gpt-4o, gpt-4o-2024-08-06, gpt-4o-2024-11-20 | $2.50 | $10.00 | $1.25 | n/a |
| gpt-4o-mini, gpt-4o-mini-2024-07-18 | $0.15 | $0.60 | $0.075 | n/a |
| *any other model (fallback)* | $2.00 | $10.00 | $0.10 | $2.50 |

### Google

| Model | Input | Output | Cache read | Cache write |
|-------|-------|--------|------------|-------------|
| gemini-4-carbon | $4.00 | $20.00 | $0.20 | n/a |
| gemini-4-neon | $3.00 | $15.00 | $0.15 | n/a |
| gemini-4-hydrogen, gemini-helium | $1.50 | $7.50 | $0.075 | n/a |
| gemini-3.8-flash, gemini-3.6-flash | $0.75 | $3.75 | $0.075 | n/a |
| gemini-3.5-flash-lite | $0.30 | $2.50 | $0.03 | n/a |
| gemini-3.1-pro-preview | $2.00 | $12.00 | $0.20 | n/a |
| gemini-3.1-flash-lite | $0.25 | $1.50 | $0.025 | n/a |
| gemini-3-flash-preview | $0.50 | $3.00 | $0.05 | n/a |
| gemini-2.5-pro | $1.25 | $10.00 | $0.125 | n/a |
| gemini-2.5-flash-lite | $0.10 | $0.40 | $0.01 | n/a |
| *any other model (fallback)* | $1.50 | $7.50 | $0.075 | n/a |

## Update policy

- Pricing tables are updated when major provider price changes are published.
- The `pricing-version` input lets you pin a known table.
- Always verify against the official provider pricing pages for production budgeting.
- Node (`src/pricing.js`) and Python (`python/pricing.py`) tables are kept in sync.

## Limitations

- Does not account for committed-use discounts, enterprise agreements, or subscription bundles.
- Cache pricing models differ across providers; the Action uses the closest public figures.
- Some models or providers may fall back to default rates if an exact match is not present.
- Rates are the standard tier for short prompts. Higher long-prompt rates are not applied: Claude Haiku 5.5 above 100K tokens (5x), OpenAI GPT-5.4 and newer (except GPT-5.4 mini) above 272K (2x input, 1.5x output), Gemini 3.1 Pro above 200K.
- Anthropic cache writes use the 5-minute rate. Google cache storage is not included.
- `input-tokens` must not include cached tokens. OpenAI and Google report cached tokens inside the input count, so subtract them first or they are counted twice.
