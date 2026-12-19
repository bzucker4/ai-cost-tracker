# AI Cost Tracker

**GitHub Action that makes LLM / AI-agent token usage and estimated cost visible inside your workflows and pull requests.**

Teams running Claude Code, GitHub Agentic Workflows, Codex, or custom agents often have little visibility into how many tokens (and dollars) each run consumes. This Action closes that gap with a lightweight, permission-minimal reporter and optional budget gate.

## Features

- Accepts explicit token counts or a JSON / JSONL token file
- Calculates estimated cost from transparent, versioned pricing tables
- Writes a clean summary to the Actions job summary
- Optionally posts or updates a PR comment
- Supports simple budget thresholds (`warn` or `fail`)
- Emits machine-readable outputs for downstream steps
- No external services required

> **Important**: Cost figures are estimates based on public list prices. Your actual billed amount may differ (especially under committed use, enterprise agreements, or subscription plans).

## Implementations

Two equivalent implementations are provided:

| Implementation | Entry point | Runtime | Notes |
|----------------|-------------|---------|-------|
| **Node.js** (default) | `action.yml` → `src/index.js` | Node 20 | Uses official `@actions/*` packages |
| **Python** | `action-python.yml` → `python/main.py` | Python 3 (stdlib only) | Zero external dependencies |

Both share the same inputs, outputs, pricing tables, and behaviour.

### Node.js (default)

```yaml
- name: Track AI cost
  uses: your-username/ai-cost-tracker@v1
  with:
    provider: anthropic
    model: claude-sonnet-4
    input-tokens: ${{ steps.agent.outputs.input_tokens }}
    output-tokens: ${{ steps.agent.outputs.output_tokens }}
    budget-usd: '0.50'
    on-budget-exceeded: warn
    post-pr-comment: true
  env:
    GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

### Python (composite)

```yaml
- name: Track AI cost (Python)
  uses: your-username/ai-cost-tracker/action-python.yml@v1
  with:
    provider: anthropic
    model: claude-sonnet-4
    input-tokens: ${{ steps.agent.outputs.input_tokens }}
    output-tokens: ${{ steps.agent.outputs.output_tokens }}
    budget-usd: '0.50'
    post-pr-comment: true
```

Most users should prefer the default Node.js entry point. Use the Python variant when you want zero Node dependencies or already run Python in the job.

## Inputs

| Input | Required | Default | Description |
|-------|----------|---------|-------------|
| `input-tokens` | No | `0` | Prompt / input tokens |
| `output-tokens` | No | `0` | Completion / output tokens |
| `cache-read-tokens` | No | `0` | Cache-read tokens |
| `cache-write-tokens` | No | `0` | Cache-write tokens |
| `provider` | No | `anthropic` | `anthropic`, `openai`, `google`, or `other` |
| `model` | No | `claude-sonnet-4` | Model identifier |
| `budget-usd` | No | — | Optional USD budget |
| `on-budget-exceeded` | No | `warn` | `warn` or `fail` |
| `post-pr-comment` | No | `false` | Post / update a PR comment |
| `token-file` | No | — | Path to JSON or JSONL token data |
| `pricing-version` | No | `2026-12` | Pricing table version |

## Outputs

| Output | Description |
|--------|-------------|
| `estimated-cost-usd` | Estimated cost (e.g. `"0.0423"`) |
| `total-tokens` | Sum of all token types |
| `over-budget` | `"true"` or `"false"` |
| `summary-markdown` | Full markdown summary |

## Examples

See the `examples/` directory:

- `basic-tokens.yml` – explicit token counts
- `with-budget.yml` – budget gate
- `token-file.yml` – reading from an artifact
- `python-basic.yml` – Python composite example

## Local testing (Python)

```bash
bash scripts/test-python-local.sh
```

This runs several smoke tests (basic counts, budget warn/fail, JSON and JSONL token files) without a GitHub runner.

## Pricing

Pricing tables are maintained in both implementations:

- Node.js: `src/pricing.js`
- Python: `python/pricing.py`

They are kept in sync and documented in `docs/pricing.md`.  
Pin `pricing-version` if you need long-term stability.

## Permissions

The Action itself needs no special permissions beyond what your workflow already has.  
When `post-pr-comment: true`, the workflow must grant `pull-requests: write` (or use the default `GITHUB_TOKEN` with appropriate permissions).

## Publishing checklist

1. Replace every `your-username` placeholder (README, examples, `FUNDING.yml`).
2. Run `bash scripts/test-python-local.sh` and the workflow in `.github/workflows/test.yml`.
3. Create the GitHub repository and push `main`.
4. Create a release tag (e.g. `v1.0.0`). Consumers can then reference `@v1`.
5. Optionally list the Action on the GitHub Marketplace (AI Assisted category is a good fit).
6. Enable GitHub Sponsors and update `.github/FUNDING.yml`.

## Support & Sponsorship

This Action is free and open source (MIT).

If it saves you time or money, consider sponsoring ongoing maintenance:

- [GitHub Sponsors](https://github.com/sponsors/your-username) (preferred)
- Buy Me a Coffee link can be added here

Issues, feature requests, and pull requests are welcome.

## License

MIT
