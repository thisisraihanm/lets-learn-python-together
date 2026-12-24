# Lesson 4: Building Up Strings (The Snowball Pattern)

> Status: **[COMPLETED]** · Matching runnable file: [exercises/lesson_04.py](../exercises/lesson_04.py)

## Mental Picture: The Empty Necklace

Start with an **empty string necklace** (`''` — zero beads) before the conveyor belt starts, and snap each tile onto it as it passes.

## Core Concepts: The 3-Part Accumulator Pattern

1. **Start empty before the loop:** `built = ''`
2. **Grow it inside the loop:** `built = built + letter`
3. **Print inside the loop** to see every step (`C`, `CA`, `CAT`), **or after the loop** to see only the finished result (`CAT`).

## Grown-Up Why

The Accumulator Pattern powers shopping cart totals, log counters, and report builders. The **#1 beginner trap** is putting `built = ''` inside the loop, which wipes progress on every lap.

## Real Beginner Bugs & "Aha!" Moments

- Adding `'-'` inside the loop (`result = result + char + '-'`) attaches a dash on **every** lap (`H-I-`, not `HI-`).
- Symbols like `*` must be in quotes (`'*'`) to be treated as text tiles rather than math multiplication.
- **The Left-Wall Rule:** every line starts at 0 spaces unless it sits inside a colon (`:`) block.

## My Challenge Solutions

1. Traced a loop adding `'-'` to `'HI'` -> `H-I-`.
2. Fixed the reset bug by moving `built = ''` above `for letter in 'DOG':`.
3. Final 5-line program producing `S*U*N*`:

```python
word = 'SUN'
result = ''
for letter in word:
    result = result + letter + '*'
print(result)
```
