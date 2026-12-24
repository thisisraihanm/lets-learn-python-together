# Phase 06 — Files and Errors

Goal of this phase: **data that survives a reboot, and programs that don't crash on bad input.**

## Checklist

- [ ] Reading a text file with `open()` and `with`
- [ ] Writing files, including appending vs overwriting (`"w"` vs `"a"`)
- [ ] Reading line by line; `.strip()` to clean line endings
- [ ] `try` / `except` — catching specific errors (`FileNotFoundError`, `ValueError`)
- [ ] The `csv` module: `csv.reader`, `csv.writer`, `csv.DictReader`/`DictWriter`

## Why this matters for IT ops

Real-world exports are messy: vendor CSVs with trailing spaces, mixed capitalization of "Active"/"active", a missing serial number here and there. If your script crashes on row 200 of 800, you've automated nothing. Handling bad rows is the job.

## Milestone exercise

Create `assets_messy.csv` in this folder (invent 8–10 rows of realistically ugly data: stray spaces, inconsistent case, two rows with a missing serial). Then build `inventory_cleaner.py` that:

- Reads the CSV with `csv.DictReader` inside a `try/except FileNotFoundError`
- Normalizes each row: strips whitespace, uppercases serials, lowercases statuses
- Skips invalid rows but logs them to `errors.log` with a reason — never crashes mid-file
- Writes the clean rows to `assets_clean.csv` with `csv.DictWriter`
- Prints a summary: X rows read, Y cleaned, Z skipped

## Your files in this folder

- `notes.md`
- `assets_messy.csv` (your invented raw data)
- `inventory_cleaner.py` and its output files
