#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$PROJECT_ROOT/logs"
mkdir -p "$LOG_DIR"
LOG_FILE="$LOG_DIR/test_run.log"
: > "$LOG_FILE"

# Prefer local .venv if present
if [ -x "$PROJECT_ROOT/.venv/bin/python" ]; then
  PY="$PROJECT_ROOT/.venv/bin/python"
else
  PY=$(command -v python || true)
fi

# Ensure project root is importable when running tests as scripts
export PYTHONPATH="$PROJECT_ROOT"

if [ -z "$PY" ]; then
  echo "No python available in PATH and no .venv found" | tee -a "$LOG_FILE"
  exit 2
fi

echo "Running tests with: $($PY --version 2>&1)" | tee -a "$LOG_FILE"

ret=0
for t in "$PROJECT_ROOT"/tests/*.py; do
  [ -e "$t" ] || continue
  echo "--- Running: $(basename "$t") ---" | tee -a "$LOG_FILE"
  if "$PY" "$t" >>"$LOG_FILE" 2>&1; then
    echo "[PASS] $(basename "$t")" | tee -a "$LOG_FILE"
  else
    echo "[FAIL] $(basename "$t")" | tee -a "$LOG_FILE"
    ret=1
  fi
done

exit $ret
