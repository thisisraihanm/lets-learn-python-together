# Lesson 2: Variables (Sticky Name Tags)

> Status: **[COMPLETED]** · Matching runnable file: [exercises/lesson_02.py](../exercises/lesson_02.py)

## Mental Picture: Sticky Name Tags

Variables are sticky name tags slapped onto values sitting on a table (`score = 10`).

## Core Concepts

- `=` is **assignment** (an action), not math equality:
  1. Solve the right side first;
  2. Peel the left name tag off the old value and stick it onto the new result.
- That is why `score = score + 5` works cleanly in Python.
- Python is **case-sensitive**: `coins` and `Coins` are separate name tags.

## Grown-Up Why

Name tags match Python's real memory model better than "boxes":

- `b = a` puts two name tags on the **same** value.
- Reassigning `a = 99` moves only `a`; `b` stays attached to the original value.
- Old values with zero name tags left are cleaned up automatically (**garbage collection**).

## My Challenge Solutions

1. Traced `x = 4`, `y = x`, `x = 10` -> `y` stays `4`.
2. Traced `coins = 50`, `coins = coins + 25` -> `coins` becomes `75`.
3. Built a string greeting with variables:

```python
pet = 'cat'
sentence = 'My pet is a ' + pet
```
