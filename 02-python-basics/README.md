# Phase 02 — Python Basics

Goal of this phase: **store data in variables and show it on screen, cleanly.**

## Checklist

- [ ] Variables and assignment (`name = "SW-STORE-01"`)
- [ ] Basic types: `str`, `int`, `float`, `bool`
- [ ] Strings: concatenation, `.upper()`, `.lower()`, `.strip()`, `.replace()`
- [ ] f-strings: `f"Device {name} is {status}"`
- [ ] `input()` and converting types with `int()` / `float()`
- [ ] `print()` with multiple arguments

## Why this matters for IT ops

Asset tags, serial numbers, ticket IDs, usernames — IT work is 80% handling text and numbers. f-strings alone will replace half the copy-paste formatting you do in emails and reports today.

## Milestone exercise

Build `asset_report.py`: ask the user for a device name, serial number, and purchase year, then print a formatted three-line report like:

```
Device : sw-store-01  (always lowercase)
Serial  : SN-8842-XK  (always UPPERCASE)
Age     : 3 years old  (calculated from the current year, not typed in)
```

Bonus: reject an empty device name and ask again.

## Your files in this folder

- `notes.md` — your written understanding of each topic (one short paragraph each beats one long essay)
- `asset_report.py` — the milestone script
