# Contributing

Thank you for considering a contribution to AI Cost Tracker.

## Development setup

```bash
git clone https://github.com/bzucker4/ai-cost-tracker.git
cd ai-cost-tracker
npm install          # for the Node.js implementation
npm run build        # rebuild dist/ after any change in src/, and commit it
```

### Local checks

```bash
# Python smoke tests (no GitHub runner required)
bash scripts/test-python-local.sh

# Node self-test (via the included workflow, or run the Action locally with act)
```

## Guidelines

1. **Keep both implementations in sync** when changing behaviour or pricing.
   - Node: `src/`
   - Python: `python/`
2. **Pricing changes** belong in both `src/pricing.js` and `python/pricing.py`, plus `docs/pricing.md`.
3. Prefer small, focused pull requests with a clear description.
4. Do not commit secrets, tokens, or real billing data.
5. Match the existing style: clear error messages, soft failures for non-critical paths (e.g. PR comments), and least-privilege defaults.

## Reporting issues

Please include:

- Action version / commit SHA
- Relevant workflow snippet (redact secrets)
- Expected vs actual behaviour
- Whether you used the Node or Python entry point

## Code of conduct

Be respectful. This is a small utility project; kindness and clarity go a long way.
