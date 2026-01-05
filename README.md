# Project environment & test helper

This repository now includes automated artifacts to create a reproducible test environment and run the project's tests.

## ✅ Files generated

- `requirements_backup.txt` — original requirements (backup)
- `requirements.txt` — audited & pinned dependencies (updated)
- `report.json` — list of dependency issues and recommended updates
- `Dockerfile` — container to reproduce the environment and run tests
- `setup.sh` — creates a clean `.venv/` and installs dependencies (Linux/macOS)
- `run_test.sh` / `run_test.bat` — run test scripts and write logs (POSIX/Windows)
- `auto_test.py` — automatic test runner that uses `.venv/` and appends env info to this README
- `.gitignore` — updated to exclude `.venv/` and `logs/`
- `logs/test_run.log` — (created when tests are run)


## ⚙️ Quick setup (Linux / macOS)

1. Create environment and install deps:

   ```bash
   ./setup.sh
   ```

2. Run tests:

   ```bash
   ./run_test.sh
   ```

3. Or run the automated tester (will append env info to this README):

   ```bash
   python auto_test.py
   ```


## ⚙️ Quick setup (Windows)

1. Create environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python -m pip install --upgrade pip setuptools wheel
   .\.venv\Scripts\python -m pip install -r requirements.txt
   ```

2. Run tests:

   ```powershell
   .\run_test.bat
   ```

3. Or run the automated tester:

   ```powershell
   python auto_test.py
   ```


## 📄 How to use `auto_test.py`

- Detects and uses `.venv/` if present (otherwise falls back to system `python`).
- Runs every `*.py` inside `tests/` with a 60s timeout each.
- Appends environment details (name, absolute path, Python/pip versions) to this README (only once per exact env path).
- Writes full output to `logs/test_run.log`.


## 🔎 Checking logs

- After running tests, open `logs/test_run.log` to see test outputs, timestamps, and pass/fail results.


---

<!-- Environment details appended by the installer/auto_test.py -->

## Environment created (automatic)
- name: `.venv`
- path: `D:\projects\v-JianzhangDong_26_01_05\oswe-mini-m23a1s255\v-JianzhangDong_26_01_05\.venv`  
- python: `Python 3.14.0`  
- pip: `pip 25.3`


## Environment (auto_test)
- name: .venv
- path: D:\projects\v-JianzhangDong_26_01_05\oswe-mini-m23a1s255\v-JianzhangDong_26_01_05\.venv\Scripts
- python: Python 3.14.0
- pip: pip 25.3 from D:\projects\v-JianzhangDong_26_01_05\oswe-mini-m23a1s255\v-JianzhangDong_26_01_05\.venv\Lib\site-packages\pip (python 3.14)
