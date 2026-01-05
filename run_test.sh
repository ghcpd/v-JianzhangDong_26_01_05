#!/bin/bash
# Test runner for Linux/macOS
# Executes all test scripts in the tests/ directory

set -e

# Check if .venv exists
if [ ! -d ".venv" ]; then
    echo "Error: Virtual environment .venv not found"
    echo "Please run setup.sh first to create the environment"
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Get absolute path
ABS_PATH=$(cd "$(dirname "$0")" && pwd)

echo "========================================="
echo "Running Tests (Linux/macOS)"
echo "========================================="
echo "Python: $(python --version)"
echo "Pip: $(pip --version)"
echo "Environment: $(which python)"
echo "Working directory: $ABS_PATH"
echo ""

# Create logs directory if it doesn't exist
mkdir -p logs

# Clear previous test log
> logs/test_run.log

# Run all test files
for test_file in tests/case_*.py; do
    if [ -f "$test_file" ]; then
        test_name=$(basename "$test_file")
        echo "Running $test_name..."
        echo "=========================================" >> logs/test_run.log
        echo "Test: $test_name" >> logs/test_run.log
        echo "Timestamp: $(date)" >> logs/test_run.log
        echo "=========================================" >> logs/test_run.log
        
        if python "$test_file" >> logs/test_run.log 2>&1; then
            echo "✓ $test_name passed"
        else
            echo "✗ $test_name failed"
            echo "Return code: $?" >> logs/test_run.log
        fi
        echo "" >> logs/test_run.log
    fi
done

echo ""
echo "========================================="
echo "Test execution completed!"
echo "See logs/test_run.log for detailed results"
echo "========================================="
