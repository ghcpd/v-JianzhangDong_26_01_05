#!/usr/bin/env bash
set -euo pipefail

# Create a virtual environment in .venv and install dependencies
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo "Virtual environment created at $(pwd)/.venv and packages installed."
