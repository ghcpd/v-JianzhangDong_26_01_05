@echo off
REM Test runner for Windows
REM Executes all test scripts in the tests/ directory

setlocal enabledelayedexpansion

REM Check if .venv exists
if not exist ".venv" (
    echo Error: Virtual environment .venv not found
    echo Please run setup.bat first to create the environment
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Get absolute path
for %%A in (.) do set ABS_PATH=%%~fA

echo =========================================
echo Running Tests (Windows)
echo =========================================
python --version
pip --version
echo Environment: %VIRTUAL_ENV%
echo Working directory: %ABS_PATH%
echo.

REM Create logs directory if it doesn't exist
if not exist "logs" mkdir logs

REM Clear previous test log
> logs\test_run.log (echo.)

REM Run all test files
for %%F in (tests\case_*.py) do (
    if exist "%%F" (
        set test_name=%%~nxF
        echo Running !test_name!...
        echo ========================================= >> logs\test_run.log
        echo Test: !test_name! >> logs\test_run.log
        echo Timestamp: %date% %time% >> logs\test_run.log
        echo ========================================= >> logs\test_run.log
        
        python %%F >> logs\test_run.log 2>&1
        if !errorlevel! equ 0 (
            echo ^✓ !test_name! passed
        ) else (
            echo ^✗ !test_name! failed
            echo Return code: !errorlevel! >> logs\test_run.log
        )
        echo. >> logs\test_run.log
    )
)

echo.
echo =========================================
echo Test execution completed!
echo See logs\test_run.log for detailed results
echo =========================================

endlocal
