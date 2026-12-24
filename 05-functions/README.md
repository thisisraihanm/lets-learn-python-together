# Phase 05 — Functions

Goal of this phase: **write logic once, use it everywhere.**

## Checklist

- [ ] `def`, parameters and `return`
- [ ] Default parameter values
- [ ] Keyword arguments (why `add_device(name="PC-114")` reads better than `add_device("PC-114")`)
- [ ] Multiple return values (returning a tuple)
- [ ] Local vs global scope — and why globals are a last resort
- [ ] Docstrings: the `"""what this does"""` line at the top of a function

## Why this matters for IT ops

The jump from "a script that works" to "a tool I can reuse on Monday at work" is almost always the function boundary. Functions are also how you'll survive your own code three months later.

## Milestone exercise

Refactor Phase 04's `inventory.py` into functions — copy it here as `inventory_v2.py` and restructure:

- `add_device(devices, name, device_type, ip, location, status)`
- `find_by_location(devices, location)` and `find_by_status(devices, status)` — both `return` results instead of printing
- `print_report(devices)` — the only place that prints
- A `main()` function that wires it all together and is called at the bottom

Rule for this milestone: **no function both calculates and prints.** Feel why that separation pays off.

## Your files in this folder

- `notes.md`
- `inventory_v2.py`
