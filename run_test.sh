#!/usr/bin/env bash
set -euo pipefail
# create venv if missing
if [ ! -d ".venv" ]; then
  ./setup.sh
fi
# use venv python to run auto_test.py
. .venv/bin/activate
python auto_test.py
echo "Tests executed. See logs/test_run.log for results."