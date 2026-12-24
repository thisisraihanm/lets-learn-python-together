# Phase 01 — Setup

Goal of this phase: **a working Python environment and one script that proves it.**

## Checklist

- [ ] Install Python 3 from [python.org](https://www.python.org/downloads/) (tick "Add Python to PATH" on Windows)
- [ ] Install [Visual Studio Code](https://code.visualstudio.com/) + the Python extension
- [ ] Open a terminal (PowerShell / cmd on Windows, Terminal on Linux) and run `python --version`
- [ ] Understand the difference between `python` (runs scripts) and `pip` (installs packages)
- [ ] Run the `check_env.py` script in this folder and read its output

## Why this matters for IT ops

Every machine you touch as an IT Officer is different — different OS, different PATH issues, different pre-installed Python versions. Verifying an environment before using it is the exact muscle you already use when imaging devices. This phase just aims it at your own developer setup.

## Milestone exercise

Run `check_env.py` with `python check_env.py`. Then edit it to also print your username with:

```python
import getpass
print(getpass.getuser())
```

Commit both the script and your version of the output (paste the output into your `notes.md`).

## Your files in this folder

- `notes.md` — anything you struggled with during install (Windows PATH problems are a classic — write them down; future-you will thank you)
