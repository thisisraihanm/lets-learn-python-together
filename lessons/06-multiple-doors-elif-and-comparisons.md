# Lesson 6: Multiple Doors (elif) and New Comparisons

> Status: **[COMPLETED]** · Matching runnable file: [exercises/lesson_06.py](../exercises/lesson_06.py)

## Mental Picture: The Coin Sorter

A **top-to-bottom coin sorter**: a coin rolls past each slot in order until it fits one, or falls into the `else` catch-all tray at the bottom.

## Core Concepts

- `elif` ("else, if") chains for 3+ branches.
- All 6 comparison operators: `==`, `!=` (not equal), `>`, `<`, `>=`, `<=`.

## Grown-Up Why

- **The One-Door Rule:** an `if / elif / else` chain enters **at most one door** and skips everything below once a `True` condition matches — so order matters (e.g., check `>= 90` before `>= 50`).
- Use stacked independent `if` statements only when you intentionally want multiple doors to be able to open.

## My Challenge Solutions

1. Traced `temp = 35` -> `Hot`.
2. Traced `color != 'red'` with `'green'` -> `Go!`.
3. Battery level checker:

```python
battery = 15
if battery <= 20:
    print('Low battery')
elif battery <= 80:
    print('Normal')
else:
    print('Almost full')
```
