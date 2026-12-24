# The Roadmap — Zero to IT-Ops Automation in Python

Ten phases from absolute beginner to a working automation toolkit. Estimated pace assumes evenings-and-weekends learning alongside a full-time job — **treat every duration as a suggestion, not a deadline.**

| # | Phase | Goal | Key topics | Milestone | Est. pace |
|---|---|---|---|---|---|
| 01 | [Setup](01-setup/) | Install everything and run a first script | Python install, VS Code, terminal basics, `python` vs `pip` | `check_env.py` runs on your machine | 1 week |
| 02 | [Python basics](02-python-basics/) | Store and display data | Variables, numbers, strings, f-strings, `input()`, type conversion | Asset-tag report generator | 2 weeks |
| 03 | [Control flow](03-control-flow/) | Make decisions and repeat work | `if/elif/else`, comparisons, `while`, `for`, `break`/`continue` | Connectivity triage decision-tree script | 2 weeks |
| 04 | [Data structures](04-data-structures/) | Organize real-world data | Lists, tuples, dictionaries, sets, nesting, loops over data | Queryable device inventory (list of dicts) | 2–3 weeks |
| 05 | [Functions](05-functions/) | Stop copy-pasting code | `def`, parameters, `return`, default values, scope, refactoring | Inventory refactored into clean functions | 2 weeks |
| 06 | [Files & errors](06-files-and-errors/) | Data that survives a reboot | Reading/writing text files, `with`, exceptions (`try/except`), `csv` module | Messy CSV inventory cleaner + report writer | 2 weeks |
| 07 | [Modules & stdlib](07-modules-and-stdlib/) | Use Python's built-in toolbox | `import`, standard library tour (`pathlib`, `os`, `subprocess`, `datetime`, `ipaddress`), `argparse` | A proper CLI script with arguments | 2–3 weeks |
| 08 | [First tools](08-first-tools/) | Build things you'll actually use at work | `shutil.disk_usage`, batch file operations, wrapping system commands safely | Disk-space reporter · folder organizer · ping wrapper | 3–4 weeks |
| 09 | [Leveling up](09-leveling-up/) | Write code that scales | Classes and objects, `json`, third-party packages with `pip` and `venv`, a gentle look at APIs | Device/Ticket classes with JSON export | 4 weeks |
| 10 | [Capstone](10-capstone/) | Put it all together | Design, structuring a project, documentation | **IT-ops automation toolkit** (see below) | open-ended |

## The capstone, in one paragraph

By the end of Phase 10 the goal is a small command-line toolkit for daily IT-operations work: it reads a CSV of company assets, lets me filter and update devices (asset tag, user, location, status), records changes with dates, and exports tidy reports. It will combine nearly everything from the earlier phases: functions, files, exceptions, `argparse`, classes and JSON. Scope may grow — e.g. a disk-space sweep or log summarizer — but the asset-inventory core comes first.

## How to use this roadmap

- Each phase folder contains its own **README** with a topic checklist, an explanation of why it matters for IT ops, and a milestone exercise.
- Tick topics off in the phase README as you learn them, and update [progress/progress-tracker.md](progress/progress-tracker.md) when a phase starts or ends.
- Don't skip milestones — a phase isn't done until its script runs without errors.
- If a phase drags on, that's normal. Slower progress beats abandoned progress.
