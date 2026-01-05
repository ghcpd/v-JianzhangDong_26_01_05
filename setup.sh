#!/usr/bin/env bash
set -euo pipefail

# Create a clean .venv, install dependencies from requirements.txt
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_PATH="$PROJECT_ROOT/.venv"

if [ -d "$VENV_PATH" ]; then
  echo "Removing existing .venv/..."
  rm -rf "$VENV_PATH"
fi

python -m venv "$VENV_PATH"
"$VENV_PATH/bin/python" -m pip install --upgrade pip setuptools wheel
"$VENV_PATH/bin/python" -m pip install -r "$PROJECT_ROOT/requirements.txt"

echo "Virtual environment created at: $VENV_PATH"
"$VENV_PATH/bin/python" --version
"$VENV_PATH/bin/python" -m pip --version
