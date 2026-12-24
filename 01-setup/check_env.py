"""Day-one environment check.

Run from a terminal with:  python check_env.py
If you see the version lines printed, your Python install is working.
"""

import pathlib
import platform
import sys

print("Hello, IT world! Python is working.")
print(f"Python version : {sys.version.split()[0]}")
print(f"Implementation : {platform.python_implementation()}")
print(f"Operating system: {platform.system()} {platform.release()}")
print(f"Working folder : {pathlib.Path.cwd()}")
