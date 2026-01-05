# Project environment and test helper

This repository contains generated helper files to replicate environment and run tests.

Generated files and purpose:

- `requirements_backup.txt`: Backup of the original requirements prior to modification. ✅
- `requirements.txt`: Updated, pinned dependency versions with security & compatibility fixes. ✅
- `report.json`: Simplified report listing dependency updates and reasons. ✅
- `Dockerfile`: Container recipe to build and run tests in a Docker container. ✅
- `setup.sh`: Script to create a `.venv` and install pinned dependencies (Linux/macOS). ✅
- `run_test.sh`: Script to run tests and log results (Linux/macOS). ✅
- `run_test.bat`: Script to run tests and log results (Windows). ✅
- `auto_test.py`: Automatically runs tests using the `.venv` python and appends environment info to this README and writes logs to `logs/test_run.log`. ✅
- `orjson.py`: Small shim that provides `loads`/`dumps` when the `orjson` native package is unavailable on this platform. ✅
- `.gitignore`: Ensures `.venv/` and logs are ignored. ✅
- `logs/`: Directory created by test scripts to store `test_run.log`.

Setup instructions

1. Create the virtual environment and install dependencies (Linux/macOS):

   ./setup.sh

2. On Windows, create the venv manually and install:

   python -m venv .venv
   .\.venv\Scripts\activate
   python -m pip install -r requirements.txt

Running tests

- Linux/macOS:

  ./run_test.sh

- Windows:

  run_test.bat

- Alternatively, use the cross-platform `auto_test.py` to run tests and automatically record environment info:

  python auto_test.py

Logs

- Test output is appended to `logs/test_run.log`.

Notes

- `orjson` was replaced by a local shim to avoid requiring Rust toolchain on Windows. If you prefer the native `orjson` package, install it manually in an environment where Rust and Cargo are available.

Environment: .venv
Path: D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv\Lib\site-packages\pip (python 3.14)

Environment: .venv
Path: D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv\Lib\site-packages\pip (python 3.14)

Environment: .venv
Path: D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv\Lib\site-packages\pip (python 3.14)

Environment: .venv
Path: D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv\Lib\site-packages\pip (python 3.14)

Environment: .venv
Path: D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv
Python: Python 3.14.0
Pip: pip 25.3 from D:\projects\v-JianzhangDong_26_01_05\oswe-mini-prime-new\v-JianzhangDong_26_01_05\.venv\Lib\site-packages\pip (python 3.14)
