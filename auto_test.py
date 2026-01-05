#!/usr/bin/env python3
import os
import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
VENV_PY = ROOT / ".venv" / ("Scripts" if os.name == 'nt' else "bin") / "python"
LOGDIR = ROOT / "logs"
LOGDIR.mkdir(exist_ok=True)
LOGFILE = LOGDIR / "test_run.log"

# Determine Python/pip versions
if VENV_PY.exists():
    py_exe = str(VENV_PY)
else:
    py_exe = sys.executable

try:
    py_version = subprocess.check_output([py_exe, "--version"]).decode().strip()
except Exception:
    py_version = sys.version

try:
    pip_version = subprocess.check_output([py_exe, "-m", "pip", "--version"]).decode().strip()
except Exception:
    pip_version = "pip version unknown"

# Run unit tests using pytest
with open(LOGFILE, "a", encoding="utf-8") as f:
    f.write("---\n")
    f.write(f"Environment python: {py_exe}\n")
    f.write(f"{py_version}\n")
    f.write(f"{pip_version}\n")
    f.write("Running tests (pytest)...\n")
    f.flush()

    try:
        env = os.environ.copy()
        env['PYTHONPATH'] = str(ROOT) + os.pathsep + env.get('PYTHONPATH', '')
        rc = subprocess.call([py_exe, "-m", "pytest", "-q", "-o", "python_files=case_*.py", "tests/"], cwd=str(ROOT), env=env, stdout=f, stderr=subprocess.STDOUT)
        f.write(f"Tests finished with exit code: {rc}\n")
    except Exception as e:
        f.write(f"Test run failed: {e}\n")
        rc = 2

# Append environment info to README.md
readme = ROOT / "README.md"
info = f"\nEnvironment: .venv\nPath: {ROOT / '.venv'}\nPython: {py_version}\nPip: {pip_version}\n"
readme.write_text(readme.read_text(encoding='utf-8') + info, encoding='utf-8')

print(f"Tests executed, logs at: {LOGFILE}")
sys.exit(rc)
