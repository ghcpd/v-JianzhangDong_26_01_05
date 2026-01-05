#!/usr/bin/env python3
"""auto_test.py
- Uses the project's .venv to run all Python scripts in tests/
- Writes a comprehensive log to logs/test_run.log
- Appends environment info (name, abs path, python/pip versions) to README.md

Usage: run from project root (no args required):
    python auto_test.py
"""
from __future__ import annotations
import subprocess
import sys
import shutil
import os
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent
VENV_DIR = ROOT / ".venv"
LOG_DIR = ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "test_run.log"


def find_venv_python() -> Path | None:
    # Prefer explicit venv
    if VENV_DIR.exists():
        if sys.platform == "win32":
            p = VENV_DIR / "Scripts" / "python.exe"
        else:
            p = VENV_DIR / "bin" / "python"
        if p.exists():
            return p
    # fallback to current interpreter
    return Path(shutil.which("python")) if shutil.which("python") else None


def run_tests(python_exe: Path) -> int:
    tests = sorted(ROOT.glob("tests/*.py"))
    now = datetime.utcnow().isoformat() + "Z"
    total_ret = 0
    with LOG_FILE.open("a", encoding="utf-8") as fh:
        fh.write(f"\n===== test run: {now} =====\n")
        fh.write(f"using python: {python_exe}\n")
        for t in tests:
            fh.write(f"--- {t.name} ---\n")
            try:
                env = os.environ.copy()
                env.setdefault("PYTHONPATH", str(ROOT))
                proc = subprocess.run([str(python_exe), str(t)], capture_output=True, text=True, timeout=60, env=env)
                fh.write(proc.stdout or "")
                if proc.stderr:
                    fh.write("--- STDERR ---\n")
                    fh.write(proc.stderr)
                if proc.returncode == 0:
                    fh.write(f"[PASS] {t.name}\n")
                else:
                    fh.write(f"[FAIL] {t.name} (exit={proc.returncode})\n")
                    total_ret = max(total_ret, proc.returncode)
            except subprocess.TimeoutExpired as exc:
                fh.write(f"[FAIL] {t.name} (timeout)\n")
                total_ret = max(total_ret, 124)
    return total_ret


def get_versions(python_exe: Path) -> tuple[str, str]:
    pv = subprocess.run([str(python_exe), "--version"], capture_output=True, text=True).stdout.strip()
    pipv = subprocess.run([str(python_exe), "-m", "pip", "--version"], capture_output=True, text=True).stdout.strip()
    return pv, pipv


def append_env_to_readme(python_exe: Path) -> None:
    readme = ROOT / "README.md"
    pv, pipv = get_versions(python_exe)
    content = (
        "\n## Environment (auto_test)\n"
        f"- name: .venv\n"
        f"- path: {python_exe.parent}\n"
        f"- python: {pv}\n"
        f"- pip: {pipv}\n"
    )
    # Append only once per exact python path to avoid spamming
    existing = readme.read_text(encoding="utf-8") if readme.exists() else ""
    if str(python_exe.parent) not in existing:
        readme.write_text(existing + content, encoding="utf-8")


def main() -> int:
    venv_python = find_venv_python()
    if not venv_python:
        print("No python interpreter found (no .venv and no python in PATH).", file=sys.stderr)
        return 2

    pv, pipv = get_versions(venv_python)
    print(f"Running tests with {pv} ({pipv})")

    rc = run_tests(venv_python)
    append_env_to_readme(venv_python)
    print(f"Test run finished — logs written to: {LOG_FILE}")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
