@echo off

REM Run tests script for Windows

call .venv\Scripts\activate

if not exist logs mkdir logs

python -m pytest tests/ -v > logs\test_run.log 2>&1

echo Tests completed. Check logs\test_run.log