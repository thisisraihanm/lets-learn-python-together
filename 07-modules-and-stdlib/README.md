# Phase 07 — Modules and the Standard Library

Goal of this phase: **stop writing everything yourself; use Python's built-in toolbox.**

## Checklist

- [ ] `import module` vs `from module import thing`
- [ ] `pathlib` — modern file and folder handling (`Path`, `.exists()`, `.glob()`)
- [ ] `datetime` — parsing and formatting dates and timestamps
- [ ] `subprocess` — running an external command from Python **(know the risks of passing user input to a shell)**
- [ ] `ipaddress` — validating and working with IP addresses and subnets
- [ ] `argparse` — giving your script command-line arguments like a real tool

## Why this matters for IT ops

`pathlib` + `subprocess` + `ipaddress` + `argparse` is the core toolkit of almost every IT-automation script you'll ever write: find files, run a command, validate an address, accept options. This phase turns your scripts from "double-click and answer questions" into real CLI tools.

## Milestone exercise

Build `host_check.py` — a first proper CLI tool:

- Uses `argparse` to accept `host_check.py <ip-or-subnet>` plus an optional `--timeout` value
- Uses `ipaddress` to reject anything that isn't a valid IP address or CIDR subnet before doing anything else
- Uses `subprocess` to run the system ping command against each host and reports reachability
- Uses `datetime` to timestamp the results
- Note in comments: Windows ping uses `-n` for count, Linux/macOS use `-c` — handle at least one OS explicitly, and document the other as an exercise

## Your files in this folder

- `notes.md` (include a short section: why passing raw user input into a shell command is dangerous, and what a safe alternative looks like)
- `host_check.py`
