# Lesson 9: Changing Lists (Swapping and .append())

> Status: **[TAUGHT / IN PROGRESS]** — challenge not answered yet · Matching runnable file: [exercises/lesson_09.py](../exercises/lesson_09.py)

## Mental Picture: The Expandable Cubby Shelf

An **expandable plastic cubby shelf** where you can swap items inside an existing cubby (`bag[1] = 'mango'`) or snap a new cubby onto the right end (`bag.append('cookie')`).

## Core Concepts

- **Updating a cubby in place:** `list[index] = new_value`.
- `.append()` is a **method** (a built-in tool called with a dot `.`).
- **Building a new list from an empty list** (`bigger = []`) inside a `for` loop using `.append()`.

## Grown-Up Why

- Lists are **mutable** (clay — can be changed in place); strings are **immutable** (stone — `'CAT'[0] = 'B'` raises a `TypeError`).
- **The #1 `.append()` Trap:** `.append()` modifies the list in place **and returns `None`**. Writing `scores = scores.append(30)` overwrites `scores` with `None`. Always write `scores.append(30)` on its own line.

## Pending Lesson 9 Challenge (Not Answered Yet)

1. Trace `snacks = ['apple', 'nuts']`, `snacks[0] = 'mango'`, `snacks.append('cake')`, `print(snacks)`.
2. Fix `scores = scores.append(30)` so `print(scores)` outputs `[10, 20, 30]`.
3. Write a 4-line program starting with `pets = ['dog', 'cat']`, swapping `'cat'` to `'parrot'`, appending `'turtle'`, and printing `pets`.

*Challenge answers coming after my next tutor session — they will be added to this file, the runnable exercise, and PROGRESS.md.*
