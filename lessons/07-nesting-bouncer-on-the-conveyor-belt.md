# Lesson 7: Putting a Bouncer on the Conveyor Belt (Nesting)

> Status: **[COMPLETED]** · Matching runnable file: [exercises/lesson_07.py](../exercises/lesson_07.py)

## Mental Picture: The Quality-Control Inspector

A quality-control **inspector with a clicker counter** (`count = 0`) standing beside the `for` loop conveyor belt.

## Core Concepts: Nesting and the Indentation Staircase

Putting an `if` inside a `for` loop creates the Indentation Staircase:

- **Level 0** (0 spaces — Left Wall): main program flow
- **Level 1** (4 spaces — inside `for`): runs for **every** item
- **Level 2** (8 spaces — inside `if`): runs only when **inside the loop AND the condition is `True`**

## Grown-Up Why

Loop + Decision + Accumulator is the engine behind **counting** (`count = count + 1`) and **filtering** (`clean = clean + char` when `char != '-'`). Indentation controls ownership — moving `print(count)` between Level 0, 1, and 2 changes when it runs. Good style: use general loop variable names like `letter` rather than specific letters like `P`.

## My Challenge Solutions

1. Traced a hyphen filter on `'h-e-y'` -> `hey`.
2. Fixed an indentation bug by moving `print(count)` back to Level 0 so it prints `2` once at the end.
3. Counting `'p'` in `'apple'` -> prints `2`:

```python
word = 'apple'
count = 0
for letter in word:
    if letter == 'p':
        count = count + 1
print(count)
```
