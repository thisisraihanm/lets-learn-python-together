# Phase 04 — Data Structures

Goal of this phase: **hold many things at once, and find them again.**

## Checklist

- [ ] Lists: indexing, slicing, `.append()`, `.remove()`, `in`, `len()`, `sorted()`
- [ ] Tuples: when to prefer immutability (e.g. a fixed (row, rack) location)
- [ ] Dictionaries: keys and values, `.get()`, adding/updating, iterating `.items()`
- [ ] Sets: fast membership tests, de-duplication
- [ ] Nesting: a list of dictionaries — the single most useful pattern in this phase

## Why this matters for IT ops

Your asset register is a list of records; each record is a dictionary of fields. Learn to model that in Python and you're 60% of the way to automating your asset management job.

## Milestone exercise

Build `inventory.py`:

- Store at least 5 devices as a list of dictionaries with fields: `name`, `type`, `ip`, `location`, `status`
- Print a numbered table of all devices
- Ask the user for a location, then print only the devices at that location
- Ask for a status (`active` / `faulty` / `spare`) and print only the matching ones
- Report the count of each status at the end

Bonus: collect the names of faulty devices into a set, to see how de-duplication feels when the same device is reported twice.

## Your files in this folder

- `notes.md`
- `inventory.py`
