# Phase 10 — Capstone

Goal of this phase: **one real project that combines everything.**

The capstone is deliberately chosen from your actual job: **an IT-ops asset & inventory toolkit.**

## Scope

A command-line toolkit, `itoolkit.py`, with subcommands (via `argparse`):

- `itoolkit load --file assets.csv` — import devices from CSV (reusing your Phase 06 cleaning logic)
- `itoolkit list --status faulty --location plant-2` — filter and print the inventory
- `itoolkit update <serial> --status spare --location wh-1` — update a device and log the change with a `datetime` stamp
- `itoolkit history <serial>` — show the change log for one device
- `itoolkit export --format csv` (and/or `json`) — write a report; see [the roadmap](../ROADMAP.md) for the full vision

Under the hood it should use your Phase 09 `Device` class, keep data in `inventory.json` between runs, and never crash on a missing file or bad serial — friendly errors instead.

## Suggested order of work

1. Write the spec first (inputs → outputs for each subcommand), as a `SPEC.md` in this folder
2. Data model + persistence (load/save) — get one round-trip working before any CLI polish
3. One subcommand at a time; commit after each. Small commits beat perfect ones
4. Test with a deliberately messy CSV from day one

## Definition of done

- All subcommands work on real data without crashing
- `README` in this folder: what it does, how to run it, an example session
- You have used it at work at least once, and the tracker's "Tools I've built" table links to it

## After the capstone

Ideas already on the shelf for the next adventure: a log summarizer, a network sweep over a whole subnet, scheduled health reports, a small web dashboard. By then you'll be choosing your own projects — which is the actual goal of this repo.
