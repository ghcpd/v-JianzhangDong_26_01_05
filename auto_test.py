#!/usr/bin/env python
"""
auto_test.py - Automatic Test Runner
Detects the environment and runs all test cases with comprehensive logging.
"""

import os
import sys
import subprocess
import json
from pathlib import Path
from datetime import datetime


def get_environment_info():
    """Get current Python environment information."""
    env_info = {
        "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
        "python_executable": sys.executable,
        "venv_active": hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix),
        "venv_path": os.environ.get('VIRTUAL_ENV', 'None'),
        "pip_version": get_pip_version(),
        "working_directory": os.getcwd(),
    }
    return env_info


def get_pip_version():
    """Get installed pip version."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            # Extract version from output like "pip 25.3 from ..."
            parts = result.stdout.split()
            if len(parts) >= 2:
                return parts[1]
    except Exception:
        pass
    return "Unknown"


def create_logs_directory():
    """Create logs directory if it doesn't exist."""
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    return logs_dir


def run_test_file(test_file, log_file):
    """Run a single test file and log results."""
    test_name = test_file.name
    log_file.write(f"\n{'=' * 70}\n")
    log_file.write(f"Test: {test_name}\n")
    log_file.write(f"Start Time: {datetime.now().isoformat()}\n")
    log_file.write(f"Test File: {test_file.absolute()}\n")
    log_file.write(f"{'=' * 70}\n\n")
    
    try:
        # Set PYTHONPATH to include the project root
        env = os.environ.copy()
        project_root = str(Path.cwd())
        if 'PYTHONPATH' in env:
            env['PYTHONPATH'] = f"{project_root}{os.pathsep}{env['PYTHONPATH']}"
        else:
            env['PYTHONPATH'] = project_root
        
        result = subprocess.run(
            [sys.executable, str(test_file)],
            capture_output=True,
            text=True,
            timeout=60,
            env=env,
            cwd=project_root
        )
        
        # Write stdout
        if result.stdout:
            log_file.write("STDOUT:\n")
            log_file.write(result.stdout)
            log_file.write("\n")
        
        # Write stderr
        if result.stderr:
            log_file.write("STDERR:\n")
            log_file.write(result.stderr)
            log_file.write("\n")
        
        # Write return code
        log_file.write(f"\nReturn Code: {result.returncode}\n")
        
        if result.returncode == 0:
            print(f"✓ {test_name} PASSED")
            return True
        else:
            print(f"✗ {test_name} FAILED (exit code: {result.returncode})")
            return False
            
    except subprocess.TimeoutExpired:
        log_file.write("ERROR: Test execution timed out (60 seconds)\n")
        print(f"✗ {test_name} TIMEOUT")
        return False
    except Exception as e:
        log_file.write(f"ERROR: {str(e)}\n")
        print(f"✗ {test_name} ERROR: {str(e)}")
        return False


def run_all_tests():
    """Run all test cases and generate comprehensive log."""
    
    print("\n" + "=" * 70)
    print("Automated Test Runner")
    print("=" * 70 + "\n")
    
    # Get environment info
    env_info = get_environment_info()
    
    print("Environment Information:")
    print(f"  Python Version: {env_info['python_version']}")
    print(f"  Python Executable: {env_info['python_executable']}")
    print(f"  Virtual Environment: {env_info['venv_active']}")
    if env_info['venv_path'] != 'None':
        print(f"  Virtual Env Path: {env_info['venv_path']}")
    print(f"  Pip Version: {env_info['pip_version']}")
    print(f"  Working Directory: {env_info['working_directory']}")
    print()
    
    # Create logs directory
    logs_dir = create_logs_directory()
    log_file_path = logs_dir / "test_run.log"
    
    # Open log file
    with open(log_file_path, 'w') as log_file:
        # Write header
        log_file.write("TEST RUN LOG\n")
        log_file.write(f"Generated: {datetime.now().isoformat()}\n")
        log_file.write(f"Python Version: {env_info['python_version']}\n")
        log_file.write(f"Python Executable: {env_info['python_executable']}\n")
        log_file.write(f"Pip Version: {env_info['pip_version']}\n")
        log_file.write(f"Virtual Environment: {env_info['venv_active']}\n")
        if env_info['venv_path'] != 'None':
            log_file.write(f"Virtual Environment Path: {env_info['venv_path']}\n")
        log_file.write(f"Working Directory: {env_info['working_directory']}\n")
        log_file.write(f"\n{'=' * 70}\n")
        log_file.write("TEST EXECUTION SUMMARY\n")
        log_file.write(f"{'=' * 70}\n\n")
        
        # Find and run test files
        tests_dir = Path("tests")
        if not tests_dir.exists():
            print(f"Error: tests directory not found at {tests_dir.absolute()}")
            log_file.write(f"Error: tests directory not found\n")
            return False
        
        test_files = sorted(tests_dir.glob("case_*.py"))
        
        if not test_files:
            print("No test files found (looking for case_*.py)")
            log_file.write("No test files found (looking for case_*.py)\n")
            return False
        
        print(f"Found {len(test_files)} test file(s):\n")
        
        # Run each test
        results = {}
        passed = 0
        failed = 0
        
        for test_file in test_files:
            success = run_test_file(test_file, log_file)
            results[test_file.name] = success
            if success:
                passed += 1
            else:
                failed += 1
        
        # Write summary
        log_file.write("\n" + "=" * 70 + "\n")
        log_file.write("TEST SUMMARY\n")
        log_file.write("=" * 70 + "\n\n")
        log_file.write(f"Total Tests: {len(test_files)}\n")
        log_file.write(f"Passed: {passed}\n")
        log_file.write(f"Failed: {failed}\n")
        log_file.write(f"Success Rate: {(passed / len(test_files) * 100):.1f}%\n")
        log_file.write(f"Completed: {datetime.now().isoformat()}\n")
    
    # Print summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Total Tests: {len(test_files)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Success Rate: {(passed / len(test_files) * 100):.1f}%")
    print(f"\nLog file: {log_file_path.absolute()}")
    print("=" * 70 + "\n")
    
    return failed == 0


if __name__ == "__main__":
    try:
        success = run_all_tests()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)
