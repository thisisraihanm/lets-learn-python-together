# Lesson 8: Lists and Counting from Zero (Numbered Cubbies)

> Status: **[COMPLETED]** · Matching runnable file: [exercises/lesson_08.py](../exercises/lesson_08.py)

## Mental Picture: Numbered Cubbies

A list is a **wooden shelf of numbered cubbies**, written with square brackets: `fruits = ['apple', 'banana', 'cherry']`.

## Core Concepts

- Looping over a list hands you **one whole item per lap** (`for fruit in fruits:`).
- **Indexing** (`fruits[0]`) grabs one specific cubby.
- **The Zero Rule:** counting starts at `0`, not `1`. Stepping past the last cubby (`colors[3]` on a 3-item list) crashes with an `IndexError`.

## Grown-Up Why

Think of an index as **"steps walked from the starting door"** (0 steps to reach the 1st cubby). Under the hood, RAM stores slots back-to-back, so `start_spot + steps` lets Python teleport straight to any index instantly.

## Real Beginner Bug & "Aha!" Moment

- For "print each number in `[5, 10, 15]` plus 1", I initially reused the Lesson 7 counter (`count = count + 1`), which counted **how many items were in the list** (3) instead of using the loop variable `number`.
- **Fix / "Aha!":** `print(number + 1)` directly inside the loop.

## My Challenge Solutions

1. `pets[1]` on `['dog', 'cat', 'fish']` -> `cat`.
2. Fixed `print(colors[3])` -> `print(colors[2])` to print `'blue'`.
3. Final 3-line loop printing `6`, `11`, `16`:

```python
nums = [5, 10, 15]
for number in nums:
    print(number + 1)
```
