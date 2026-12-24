#!/usr/bin/env bash
# Local smoke test for the Python implementation (no GitHub runner required).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/python"

echo "==> Test 1: basic token counts"
INPUT_INPUT_TOKENS=10000 \
INPUT_OUTPUT_TOKENS=2500 \
INPUT_CACHE_READ_TOKENS=500 \
INPUT_PROVIDER=anthropic \
INPUT_MODEL=claude-sonnet-5-6 \
INPUT_BUDGET_USD=1.00 \
INPUT_ON_BUDGET_EXCEEDED=warn \
INPUT_POST_PR_COMMENT=false \
python3 main.py
echo "Exit code: $?"
echo

echo "==> Test 2: over budget (should warn, exit 0)"
INPUT_INPUT_TOKENS=200000 \
INPUT_OUTPUT_TOKENS=50000 \
INPUT_PROVIDER=anthropic \
INPUT_MODEL=claude-sonnet-5-6 \
INPUT_BUDGET_USD=0.10 \
INPUT_ON_BUDGET_EXCEEDED=warn \
python3 main.py
echo "Exit code: $?"
echo

echo "==> Test 3: over budget fail mode (should exit 1)"
set +e
INPUT_INPUT_TOKENS=200000 \
INPUT_OUTPUT_TOKENS=50000 \
INPUT_PROVIDER=anthropic \
INPUT_MODEL=claude-sonnet-5-6 \
INPUT_BUDGET_USD=0.10 \
INPUT_ON_BUDGET_EXCEEDED=fail \
python3 main.py
code=$?
set -e
echo "Exit code: $code (expected 1)"
if [[ "$code" -ne 1 ]]; then
  echo "FAIL: expected exit code 1"
  exit 1
fi
echo

echo "==> Test 4: token file (JSON)"
tmp=$(mktemp)
cat > "$tmp" <<'EOF'
{"input_tokens": 8000, "output_tokens": 1200, "cache_read_tokens": 300}
EOF
INPUT_TOKEN_FILE="$tmp" \
INPUT_PROVIDER=openai \
INPUT_MODEL=gpt-6.2-sol \
python3 main.py
rm -f "$tmp"
echo

echo "==> Test 5: token file (JSONL)"
tmp=$(mktemp)
cat > "$tmp" <<'EOF'
{"input_tokens": 1000, "output_tokens": 200}
{"input_tokens": 500, "output_tokens": 100, "cache_read_tokens": 50}
EOF
INPUT_TOKEN_FILE="$tmp" \
INPUT_PROVIDER=anthropic \
INPUT_MODEL=claude-haiku-5-5 \
python3 main.py
rm -f "$tmp"
echo

echo "==> All local Python smoke tests passed."
