#!/usr/bin/env python3

import subprocess
import sys
import os
import platform

def main():
    # Ensure we are in the correct directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    # Create logs directory if not exists
    os.makedirs('logs', exist_ok=True)

    # Run pytest on tests directory
    result = subprocess.run([
        sys.executable, '-m', 'pytest', 'tests/', '-v'
    ], capture_output=True, text=True)

    # Write to log
    with open('logs/test_run.log', 'w') as f:
        f.write(result.stdout)
        if result.stderr:
            f.write('\nSTDERR:\n')
            f.write(result.stderr)

    # Append environment info to README.md
    env_info = f"""
## Environment Information
- Python Version: {sys.version}
- Platform: {platform.platform()}
- Virtual Environment: {sys.executable}
- Pip Version: {subprocess.run([sys.executable, '-m', 'pip', '--version'], capture_output=True, text=True).stdout.strip()}
"""

    readme_path = 'README.md'
    if os.path.exists(readme_path):
        with open(readme_path, 'a') as f:
            f.write(env_info)
    else:
        with open(readme_path, 'w') as f:
            f.write('# Project README\n')
            f.write(env_info)

    print("Tests completed. Check logs/test_run.log")

if __name__ == '__main__':
    main()