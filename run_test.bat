@echo off
IF NOT EXIST ".venv\Scripts\python.exe" (
    call python -m venv .venv
    call .venv\Scripts\python -m pip install --upgrade pip setuptools wheel
    call .venv\Scripts\pip install -r requirements.txt
)
.venv\Scripts\python auto_test.py
ECHO Tests executed. See logs\test_run.log for results.
