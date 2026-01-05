#!/bin/bash
# Setup script for Linux/macOS
# Creates virtual environment and installs dependencies

set -e

echo "========================================="
echo "Environment Setup Script (Linux/macOS)"
echo "========================================="

# Check if Python 3.14 is available
PYTHON_CMD=""
if command -v python3.14 &> /dev/null; then
    PYTHON_CMD="python3.14"
elif command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "Using Python: $($PYTHON_CMD --version)"

# Check if .venv already exists
if [ -d ".venv" ]; then
    echo "Removing existing .venv directory..."
    rm -rf .venv
fi

# Create virtual environment
echo "Creating virtual environment..."
$PYTHON_CMD -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

echo ""
echo "========================================="
echo "Setup completed successfully!"
echo "========================================="
echo ""
echo "To activate the virtual environment, run:"
echo "  source .venv/bin/activate"
echo ""
echo "To run tests, use:"
echo "  bash run_test.sh"
echo ""
echo "Or run auto_test.py for automatic testing:"
echo "  python auto_test.py"
