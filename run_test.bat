@echo off
SETLOCAL
if not exist ".venv\Scripts\activate.bat" (
  echo .venv not found. Run setup script to create the environment.
  exit /b 1
)
call .venv\Scripts\activate.bat
if not exist logs mkdir logs
set PYTHONPATH=%CD%;%PYTHONPATH%
pytest -q -o "python_files=case_*.py" tests/ >> logs\test_run.log 2>&1
EXIT_CODE=%ERRORLEVEL%

echo Tests finished with exit code: %EXIT_CODE% >> logs\test_run.log
exit /b %EXIT_CODE%
