# Phase 03 — Control Flow

Goal of this phase: **make the script decide, and make it repeat.**

## Checklist

- [ ] Comparisons: `==`, `!=`, `<`, `>`, `and`, `or`, `not`
- [ ] `if` / `elif` / `else` and indentation (the four-space rule)
- [ ] `while` loops, including asking repeatedly until input is valid
- [ ] `for` loops with `range()` and over strings/lists
- [ ] `break` and `continue`

## Why this matters for IT ops

Every ticket you handle is secretly a decision tree: *Is it DNS? No → Is it the cable? No → Is it the driver?* Translating a triage flowchart into `if/elif/else` is the first place programming will visibly change how you troubleshoot.

## Milestone exercise

Build `triage_helper.py` — a CLI version of your connectivity triage flowchart. Example behavior:

1. Ask: "Can you ping the IP address? (y/n)"
2. If no → print "Likely L1/L2 issue: check cable, switchport, VLAN. Add findings to ticket."
3. If yes → ask: "Does the service name resolve? (y/n)"
4. If no → print "Likely DNS: check resolver config and DNS server."
5. If yes → print "Application-side: check service logs and recent changes."

Then wrap the whole flow in a loop so the script can triage several devices in one run, exiting when the user types `done`.

## Your files in this folder

- `notes.md`
- `triage_helper.py`
