@echo off
REM Windows test runner — uses .venv if present
setlocal enabledelayedexpansion
set PROJECT_ROOT=%~dp0
set LOG_DIR=%PROJECT_ROOT%logs
if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"
set LOG_FILE=%LOG_DIR%\test_run.log
break > "%LOG_FILE%"

if exist "%PROJECT_ROOT%\.venv\Scripts\python.exe" (
  set PY="%PROJECT_ROOT%\.venv\Scripts\python.exe"
) else (
  for %%P in (python.exe) do set PY=%%~$PATH:P
)

REM Ensure project root is importable when running tests as scripts
set PYTHONPATH=%PROJECT_ROOT%

if "%PY%"=="" (
  echo No python found & exit /b 2
)

echo Running tests with: %PY% --version >> "%LOG_FILE%"
set RET=0
for %%F in ("%PROJECT_ROOT%tests\*.py") do (
  if exist %%~fF (
    echo --- Running: %%~nxF --- >> "%LOG_FILE%"
    %PY% "%%~fF" >> "%LOG_FILE%" 2>&1 || set RET=1
    if !RET! EQU 0 (echo [PASS] %%~nxF >> "%LOG_FILE%") else (echo [FAIL] %%~nxF >> "%LOG_FILE%")
  )
)
exit /b %RET%
