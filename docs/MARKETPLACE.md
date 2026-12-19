# GitHub Marketplace listing (draft)

**Name:** AI Cost Tracker

**Short description:**  
Track LLM and AI-agent token usage and estimated cost in GitHub Actions. Optional budget gates and PR comments.

**Category:** AI Assisted (or Continuous Integration)

**Full description:**

AI Cost Tracker makes token usage and estimated dollar cost visible inside your CI runs and pull requests.

It works with Claude Code, GitHub Agentic Workflows, Codex, and any step that can supply token counts or a JSON/JSONL usage artifact.

**What it does**
- Accepts explicit token inputs or a token file
- Calculates estimated cost from transparent, versioned pricing tables (Anthropic, OpenAI, Google)
- Writes a clear summary to the job summary
- Optionally posts or updates a PR comment
- Supports simple budget thresholds (`warn` or `fail`)
- Emits machine-readable outputs for downstream steps

**Why it exists**  
Teams running AI agents in CI often have little visibility into spend until the bill arrives. This Action closes that gap without requiring external services or complex observability stacks.

**Implementations**
- Node.js (default) — `action.yml`
- Python (stdlib only) — `action-python.yml`

**Important**  
Costs are estimates based on public list prices and may differ from your negotiated rates.

**Links**
- Repository: https://github.com/YOUR_USERNAME/ai-cost-tracker
- Documentation: see README.md
- License: MIT
