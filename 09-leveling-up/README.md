# Phase 09 — Leveling Up

Goal of this phase: **structure data and behavior like a professional.**

## Checklist

- [ ] Classes: `class`, `__init__`, `self`, attributes, methods
- [ ] When a class is worth it (and the many times a plain dict is fine)
- [ ] `__str__` and readable objects
- [ ] The `json` module: `json.dumps` / `json.loads`, saving state between runs
- [ ] Virtual environments with `venv`, installing packages with `pip`
- [ ] First third-party package: `requests` for talking to a website or internal API (with `try/except` around the call)

## Why this matters for IT ops

Once your tools grow past ~150 lines, dicts-everywhere turns into chaos. Classes are how you model the things you already think in — Devices, Tickets, Users — and JSON is the format almost every tool and API you'll meet already speaks.

## Milestone exercise

Build `asset_model.py`:

- A `Device` class with attributes: name, type, serial, location, status, and a `last_seen` date; methods like `mark_faulty()` and `move_to(new_location)` that keep the status consistent
- A `Ticket` class with title, device (a `Device` object!), priority, and a method returning a formatted one-line summary
- Save and reload your whole inventory to/from `inventory.json` with the `json` module, so the data survives between runs
- A `main()` that demonstrates: create 3 devices, open 2 tickets, save, reload, and print a summary

Bonus (only when the core works): use `requests` to fetch your machine's public IP from a free IP-echo service and record it — with `try/except` so an offline machine just logs a warning.

## Your files in this folder

- `notes.md`
- `asset_model.py` and `inventory.json`
