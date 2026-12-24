# Release notes – v1.0.0

**AI Cost Tracker** – first public release.

## Highlights

- Track LLM / AI-agent token usage and estimated cost inside GitHub Actions
- Job summary + optional PR comment
- Optional budget gate (`warn` or `fail`)
- Dual implementation: Node.js (default) and Python (standard library only)
- Versioned pricing tables for Anthropic, OpenAI, and Google (`2026-12`, `2027-01`)
- JSON and JSONL token-file support
- Machine-readable outputs for downstream steps

## Getting started

```yaml
- name: Track AI cost
  uses: bzucker4/ai-cost-tracker@v1
  with:
    provider: anthropic
    model: claude-sonnet-5-6
    input-tokens: ${{ steps.agent.outputs.input_tokens }}
    output-tokens: ${{ steps.agent.outputs.output_tokens }}
    budget-usd: '0.50'
    post-pr-comment: true
  env:
    GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

See the README for full inputs, outputs, and examples.

## Notes

- Cost figures are estimates from public list prices.
- Sponsors and contributions are welcome.
