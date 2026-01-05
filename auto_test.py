#!/usr/bin/env python3
import subprocess
import sys
import os
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent
VENV_PY = ROOT / '.venv' / ('Scripts' if os.name == 'nt' else 'bin') / ('python.exe' if os.name == 'nt' else 'python')
LOGS = ROOT / 'logs'
LOGS.mkdir(exist_ok=True)
LOGFILE = LOGS / 'test_run.log'
TEST_DIR = ROOT / 'tests'

def get_venv_python_info(python_exe: Path):
    try:
        v = subprocess.run([str(python_exe), '--version'], capture_output=True, text=True, check=True)
        pip = subprocess.run([str(python_exe), '-m', 'pip', '--version'], capture_output=True, text=True, check=True)
        return v.stdout.strip() or v.stderr.strip(), pip.stdout.strip()
    except Exception as e:
        return f'error: {e}', ''


def run_tests(python_exe: Path):
    results = []
    env = os.environ.copy()
    env['PYTHONPATH'] = str(ROOT)
    for p in sorted(TEST_DIR.glob('*.py')):
        start = datetime.utcnow().isoformat() + 'Z'
        try:
            proc = subprocess.run([str(python_exe), str(p)], capture_output=True, text=True, timeout=120, env=env)
            ok = proc.returncode == 0
            results.append({
                'test': p.name,
                'returncode': proc.returncode,
                'stdout': proc.stdout,
                'stderr': proc.stderr,
                'start': start,
            })
        except Exception as e:
            results.append({'test': p.name, 'error': str(e), 'start': start})
    return results


def write_log(py_info, results):
    now = datetime.utcnow().isoformat() + 'Z'
    with open(LOGFILE, 'a', encoding='utf-8') as fh:
        fh.write(f'=== test run at {now} ===\n')
        fh.write(f'VENV: .venv\n')
        fh.write(f'ABS_PATH: {ROOT}\n')
        fh.write(f'PYTHON: {py_info[0]}\n')
        fh.write(f'PIP: {py_info[1]}\n')
        fh.write('\n')
        for r in results:
            fh.write(f"-- {r.get('test')} -- returncode={r.get('returncode','?')}\n")
            if r.get('stdout'):
                fh.write('STDOUT:\n')
                fh.write(r['stdout'] + '\n')
            if r.get('stderr'):
                fh.write('STDERR:\n')
                fh.write(r['stderr'] + '\n')
            if r.get('error'):
                fh.write('ERROR:\n')
                fh.write(r['error'] + '\n')
            fh.write('\n')
        fh.write('\n')


def append_readme(py_info):
    readme = ROOT / 'README.md'
    marker = '\n\n## Environment (appended by auto_test.py)\n'
    content = f"- environment: .venv\n- abs_path: {ROOT}\n- python: {py_info[0]}\n- pip: {py_info[1]}\n"
    with open(readme, 'a', encoding='utf-8') as fh:
        fh.write(marker)
        fh.write(content)


if __name__ == '__main__':
    if not VENV_PY.exists():
        print('.venv not found. Please run setup.sh / create a virtual environment first.', file=sys.stderr)
        sys.exit(2)

    py_info = get_venv_python_info(VENV_PY)
    results = run_tests(VENV_PY)
    write_log(py_info, results)
    append_readme(py_info)
    # summary to stdout
    failed = [r for r in results if r.get('returncode', 1) != 0]
    print(f"Ran {len(results)} tests, failures: {len(failed)}. Log: {LOGFILE}")
    sys.exit(1 if failed else 0)
