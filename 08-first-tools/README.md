# Phase 08 — First Tools

Goal of this phase: **three small tools you'll genuinely use at work.**

## Checklist

- [ ] `shutil` — `disk_usage`, copying and moving files
- [ ] Batch renaming and sorting files with `pathlib` and `datetime`
- [ ] Combining modules: a script that reads a folder and writes a report
- [ ] Planning before coding: writing a short spec (inputs → outputs) before each tool

## Why this matters for IT ops

This is where the repo title pays off. "Low disk space alerts" and "please organize the shared IT folder" stop being chores and start being scripts you already own. Tools built on your own pain points are also the easiest things to explain in an interview.

## Milestone exercises (pick all three, they're small)

1. **`disk_report.py`** — for each path the user passes (via `argparse`, reuse Phase 07!), report total, used and free space using `shutil.disk_usage`, with a warning line when free space is under 10%. Print a formatted table, and export a timestamped CSV report.
2. **`folder_organizer.py`** — scan a folder, group files by extension (or by year, from file modification time with `datetime.fromtimestamp`) into subfolders like `images/`, `logs/`, `2025/`. Include a `--dry-run` flag that shows what *would* move before touching anything.
3. **`screenshot_tidy.py`** (or any batch-renamer you need) — rename files to a pattern like `it-2026-12-24_001.png`, reading files with `pathlib`, sorting by modification time, never overwriting an existing name.

## Your files in this folder

- `notes.md` (include the one-paragraph spec you wrote for each tool BEFORE coding it)
- the three scripts and example outputs
