# Lesson 3: print() and for Loops (The Conveyor Belt)

> Status: **[COMPLETED]** · Matching runnable file: [exercises/lesson_03.py](../exercises/lesson_03.py)

## Mental Picture: The Megaphone and the Conveyor Belt

- `print()` is a **megaphone** that hits the "Enter" key after every call.
- A `for` loop is a **robot standing beside a conveyor belt of tiles**, picking them up one by one.

## Core Concepts

- The loop header ends with a colon: `for letter in word:`
- **Indented lines (4 spaces)** belong inside the loop and repeat for every tile.
- **Un-indented lines** (back at the left wall) run once after the loop finishes.

## Grown-Up Why

Indentation is part of Python's grammar itself — what your eyes see is guaranteed to match what the computer executes. The loop variable (`letter`) is just a normal Lesson 2 name tag, moved to the next tile on every lap.

## Real Beginner Bug & "Aha!" Moment

- **Bug:** Putting two separate `print()` calls inside a loop (`print(char)` then `print('...')`) puts each output on its own line (`S`, then `...`).
- **Fix / "Aha!":** Combine them inside one `print(char + '...')` so each pair stays on the same line (`S...`, `U...`, `N...`).

## My Challenge Solutions

1. Traced `for char in 'HI': print(char + '!')` -> `H!`, `I!`.
2. Identified that an indented `print('Done')` runs 3 times (once per letter of `'CAT'`), each on a new line.
3. Final code:

```python
name = 'SUN'
for char in name:
    print(char + '...')
```
