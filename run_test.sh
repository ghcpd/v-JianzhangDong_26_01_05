#!/usr/bin/env bash
set -euo pipefail

LOGDIR="$(pwd)/logs"
mkdir -p "$LOGDIR"
LOGFILE="$LOGDIR/test_run.log"

# Activate .venv if exists, else instruct
if [ -d ".venv" ]; then
  source .venv/bin/activate
else
  echo ".venv not found. Run setup.sh first to create the environment." | tee -a "$LOGFILE"
  exit 1
fi

# Ensure local project root is used first for imports
export PYTHONPATH="$(pwd):$PYTHONPATH"

# Run tests in tests/ using pytest and append to log
pytest -q -o "python_files=case_*.py" tests/ | tee -a "$LOGFILE"
EXIT_CODE=${PIPESTATUS[0]}

echo "Tests finished with exit code: $EXIT_CODE" | tee -a "$LOGFILE"
exit $EXIT_CODE
