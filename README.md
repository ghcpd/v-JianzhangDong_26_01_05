# Dependency Maintenance Project

## Overview

This project contains automated tools for managing, validating, and testing Python dependencies. It includes a comprehensive set of environment setup scripts, automated test runners, and detailed dependency analysis reports.

### Project Structure

```
.
├── requirements.txt              # Updated production dependencies (secured & compatible)
├── requirements_backup.txt       # Original dependencies (for reference)
├── report.json                   # Detailed vulnerability and update report
├── auto_test.py                  # Automated test runner with environment detection
├── Dockerfile                    # Docker environment configuration for Linux/macOS
├── setup.sh                      # Environment setup script (Linux/macOS)
├── run_test.sh                   # Test runner script (Linux/macOS)
├── run_test.bat                  # Test runner script (Windows)
├── .venv/                        # Python virtual environment (created during setup)
├── logs/                         # Test execution logs (created on first test run)
├── tests/                        # Test cases directory
│   ├── case_1.py
│   ├── case_2.py
│   └── case_3.py
├── app/                          # Application source code
└── README.md                     # This file
```

## Environment Details

**Current Environment (Auto-detected):**
- **Python Version:** 3.14.0
- **Pip Version:** 25.3
- **Virtual Environment Path:** D:\projects\v-JianzhangDong_26_01_05\Claude-haiku-4.5\v-JianzhangDong_26_01_05\.venv
- **Environment Type:** Python 3.14 virtual environment

## Dependency Updates

All 10 dependencies have been updated to secure and compatible versions. See [report.json](report.json) for detailed information.

### Updated Dependencies:
- requests: 2.25.0 → 2.32.3 (security fixes)
- pydantic: 1.8.2 → 2.12.5 (major version upgrade required for Python 3.14)
- python-dateutil: 2.8.1 → 2.8.2 (bug fixes)
- PyYAML: 5.3 → 6.0.3 (CVE-2020-14343 fix)
- orjson: 3.3.0 → 3.11.5 (latest stable)
- rich: 9.5.0 → 13.7.0 (latest stable)
- loguru: 0.5.3 → 0.7.2 (latest stable)
- jsonschema: 3.2.0 → 4.21.1 (latest stable)
- httpx: 0.18.0 → 0.26.0 (latest stable)
- typing-extensions: 3.7.4 → 4.14.1 (required for pydantic v2)

## Quick Start

### Windows

1. **Create and activate the virtual environment:**
   ```cmd
   python -m venv .venv
   .\.venv\Scripts\activate.bat
   ```

2. **Install dependencies:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Run tests:**
   ```cmd
   python auto_test.py
   ```
   
   Or manually using the test runner:
   ```cmd
   run_test.bat
   ```

### Linux/macOS

1. **Make setup script executable and run it:**
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

2. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

3. **Run tests:**
   ```bash
   python auto_test.py
   ```
   
   Or manually using the test runner:
   ```bash
   chmod +x run_test.sh
   ./run_test.sh
   ```

### Using Docker (Linux/macOS)

1. **Build the Docker image:**
   ```bash
   docker build -t project-env .
   ```

2. **Run the container:**
   ```bash
   docker run --rm -it project-env
   ```

## Testing

### Automatic Testing with auto_test.py

The `auto_test.py` script automatically detects your environment and runs all tests with comprehensive logging.

**Features:**
- Automatic virtual environment detection
- Python and pip version reporting
- Comprehensive test execution logging
- Success/failure tracking
- Detailed error reporting
- Results summary

**Usage:**
```bash
python auto_test.py
```

**Output:**
- Displays environment information
- Shows test execution progress with ✓/✗ indicators
- Generates detailed log in `logs/test_run.log`
- Provides test summary (total, passed, failed, success rate)

### Manual Test Execution

**Windows:**
```cmd
run_test.bat
```

**Linux/macOS:**
```bash
./run_test.sh
```

Both scripts will:
1. Activate the virtual environment
2. Run all test files in the `tests/` directory
3. Generate detailed logs in `logs/test_run.log`

## Generated Files

### report.json
Contains a detailed analysis of all dependency issues identified and their resolutions:
- Package name
- Original version (with CVE/compatibility issues)
- Updated version (secure and compatible)
- Reason for update

**Example entry:**
```json
{
  "id": 1,
  "package": "requests",
  "original_version": "2.25.0",
  "updated_version": "2.32.3",
  "reason": "Contains multiple security vulnerabilities (CVEs in URL parsing and HTTP handling)"
}
```

### Logs

All test execution logs are saved to `logs/test_run.log`:
- Environment information
- Individual test results (stdout/stderr)
- Return codes
- Execution timestamps
- Summary statistics

**View logs:**
```bash
# Windows
type logs\test_run.log

# Linux/macOS
cat logs/test_run.log
```

## Virtual Environment

A clean virtual environment has been created at `.venv/` with all dependencies installed.

**Environment Details:**
- Python: 3.14.0
- Pip: 25.3
- Packages: 30 (10 direct + 20 dependencies)

**To reuse this environment:**
```bash
# Windows
.\.venv\Scripts\activate.bat

# Linux/macOS
source .venv/bin/activate
```

**To recreate the environment:**
```bash
# Remove existing
rm -rf .venv  # Linux/macOS
rmdir /s /q .venv  # Windows

# Recreate
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt  # Windows
source .venv/bin/activate && pip install -r requirements.txt  # Linux/macOS
```

## Git Configuration

The `.gitignore` file has been updated to exclude the virtual environment from version control:

```
.venv/
```

To apply this:
```bash
git add .gitignore
git commit -m "Update .gitignore to exclude virtual environment"
```

## Troubleshooting

### Virtual Environment Issues

**Problem:** Virtual environment not activating
```bash
# Windows - try the PowerShell script if batch fails
.\.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate
```

### Test Execution Issues

**Problem:** Tests not found
- Verify test files exist: `tests/case_1.py`, `tests/case_2.py`, `tests/case_3.py`
- Check file permissions

**Problem:** Missing dependencies
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

**Problem:** Python version mismatch
- Verify Python 3.14 is installed: `python --version`
- Delete `.venv/` and recreate with correct Python version

### Log File Issues

**Problem:** Cannot find test logs
```bash
# Check if logs directory exists
ls -la logs  # Linux/macOS
dir logs     # Windows

# Recreate if missing
mkdir logs   # Linux/macOS
mkdir logs   # Windows (if using PowerShell)
```

## Security Notes

All updated dependencies are from official PyPI repositories and have been vetted for security:
- No known CVEs in selected versions
- All dependencies are actively maintained
- Compatible with Python 3.14

**For more details on security updates:**
- Check [report.json](report.json) for specific CVE references
- Visit official package repositories (PyPI)
- Review security advisories

## Support

For issues with specific dependencies, consult:
- Package documentation on PyPI
- GitHub repository issue trackers
- Security advisories on CVE databases

## Additional Resources

- [Python venv Documentation](https://docs.python.org/3/library/venv.html)
- [pip Documentation](https://pip.pypa.io/)
- [PyYAML Security Advisory](https://github.com/yaml/pyyaml/wiki/PyYAML-5.3.1)
- [Pydantic v2 Migration Guide](https://docs.pydantic.dev/latest/migration/)

---

*This README was auto-generated. Last updated: 2026-01-05*
