# Changelog

## [1.0.0] – 2026-12-19

### Added
- Initial release of AI Cost Tracker GitHub Action
- Support for explicit token inputs and JSON/JSONL token files
- Pricing tables for Anthropic, OpenAI, and Google (versions `2026-12` and `2027-01`, chosen by run date unless pinned)
- Model coverage for current Claude, GPT and Gemini models, checked against official price lists on 2026-12-24
- Job summary reporting
- Optional PR comment (create or update)
- Optional budget gate (`warn` or `fail`)
- Machine-readable outputs
- Python implementation (`python/main.py` + `python/action.yml`) using only the standard library
- Robust error handling in both Node.js and Python implementations
- Strengthened type hints in Python (`TypedDict` for token counts and cost results)
- Local Python smoke-test script (`scripts/test-python-local.sh`)
- README publishing checklist and dual-implementation guidance
- CONTRIBUTING.md, Marketplace draft, release notes, and Git setup notes
