# Changelog

## [1.0.0] – 2026-12-19

### Added
- Initial release of AI Cost Tracker GitHub Action
- Support for explicit token inputs and JSON/JSONL token files
- Pricing tables for Anthropic, OpenAI, and Google (version `2026-12`)
- Expanded model coverage (Claude 3.5 aliases, GPT-4.1 family, o3-mini, Gemini 2.x)
- Job summary reporting
- Optional PR comment (create or update)
- Optional budget gate (`warn` or `fail`)
- Machine-readable outputs
- Python implementation (`python/main.py` + `action-python.yml`) using only the standard library
- Robust error handling in both Node.js and Python implementations
- Strengthened type hints in Python (`TypedDict` for token counts and cost results)
- Local Python smoke-test script (`scripts/test-python-local.sh`)
- README publishing checklist and dual-implementation guidance
- CONTRIBUTING.md, Marketplace draft, release notes, and Git setup notes
