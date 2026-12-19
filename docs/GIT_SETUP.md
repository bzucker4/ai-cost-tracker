# Suggested Git setup and first commits

Run these from the project root after replacing placeholders.

```bash
cd /path/to/ai-cost-tracker

git init
git add .
git status

git commit -m "feat: initial release of AI Cost Tracker Action

- Node.js and Python implementations
- Token inputs and JSON/JSONL token-file support
- Versioned pricing tables (Anthropic, OpenAI, Google)
- Job summary, optional PR comments, budget gates
- Local Python smoke tests and documentation"
```

Then create the remote repository and push:

```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-cost-tracker.git
git push -u origin main

# After verifying the self-test workflow:
git tag -a v1.0.0 -m "v1.0.0 – first public release"
git push origin v1.0.0
```

Optional follow-up commits if you split work:

```text
docs: add Marketplace draft and release notes
chore: expand pricing tables and harden Node error handling
```
