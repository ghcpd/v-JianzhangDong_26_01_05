#!/bin/bash

# Run tests script for Linux/macOS

source .venv/bin/activate

mkdir -p logs

python -m pytest tests/ -v > logs/test_run.log 2>&1

echo "Tests completed. Check logs/test_run.log"