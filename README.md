# Environment + Test Runner

Overview of generated files

- `requirements_backup.txt` — original requirements (backup).
- `requirements.txt` — updated, pinned and Python-3.14-compatible dependencies.
- `report.json` — simplified report of dependency updates and reasons.
- `.venv/` — created virtual environment (ignored by git).
- `auto_test.py` — runs all scripts in `tests/` using `.venv` Python and appends environment info to this README.
- `Dockerfile` — container recipe that sets up the environment and runs `auto_test.py`.
- `setup.sh` — create `.venv` and install dependencies (Linux/macOS).
- `run_test.sh` — helper to run `auto_test.py` (Linux/macOS).
- `run_test.bat` — helper to run `auto_test.py` on Windows.
- `logs/test_run.log` — runtime test logs produced by `auto_test.py` (created when tests run).

Quick setup (Linux/macOS)

1. Create venv and install:
   ./setup.sh

2. Run tests:
   ./run_test.sh

Quick setup (Windows)

1. Create venv and install:
   python -m venv .venv
   .venv\Scripts\python -m pip install --upgrade pip setuptools wheel
   .venv\Scripts\pip install -r requirements.txt

2. Run tests:
   run_test.bat

Using Docker

- Build: docker build -t project-tests .
- Run: docker run --rm project-tests

auto_test.py usage

- Ensures `.venv` Python is used to execute every `*.py` in `tests/`.
- Writes detailed results to `logs/test_run.log` and appends environment information to this README.

Checking logs

- All test run output is appended to `logs/test_run.log`.



## Environment (appended by auto_test.py)
- environment: .venv
- abs_path: D:\projects\v-JianzhangDong_26_01_05\oswe-mini-m23a2s165\v-JianzhangDong_26_01_05
- python: Python 3.14.0
- pip: pip 25.3 from D:\projects\v-JianzhangDong_26_01_05\oswe-mini-m23a2s165\v-JianzhangDong_26_01_05\.venv\Lib\site-packages\pip (python 3.14)


## Environment (appended by auto_test.py)
- environment: .venv
- abs_path: D:\projects\v-JianzhangDong_26_01_05\oswe-mini-m23a2s165\v-JianzhangDong_26_01_05
- python: Python 3.14.0
- pip: pip 25.3 from D:\projects\v-JianzhangDong_26_01_05\oswe-mini-m23a2s165\v-JianzhangDong_26_01_05\.venv\Lib\site-packages\pip (python 3.14)


## Environment (appended by auto_test.py)
- environment: .venv
- abs_path: D:\projects\v-JianzhangDong_26_01_05\oswe-mini-m23a2s165\v-JianzhangDong_26_01_05
- python: Python 3.14.0
- pip: pip 25.3 from D:\projects\v-JianzhangDong_26_01_05\oswe-mini-m23a2s165\v-JianzhangDong_26_01_05\.venv\Lib\site-packages\pip (python 3.14)
