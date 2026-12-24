# Lesson 7: Nesting — a Bouncer on the Conveyor Belt

> **Course:** [Let's Learn Python Together](../README.md) — Lesson 7
> **You need first:** [Lesson 6: Multiple Doors (elif and Comparisons)](06-multiple-doors-elif-and-comparisons.md)
> **Runnable file:** [exercises/lesson_07.py](../exercises/lesson_07.py) — every example on this page, ready to run
> **Status:** published (taught and challenge-solved)

---

## What you'll learn

By the end of this lesson you will be able to:

1. Put an `if` **inside** a `for` loop — nesting.
2. Read any block of code using the **Indentation Staircase** (Levels 0, 1, 2).
3. Build the two fundamental patterns of real programs: **counting** and **filtering**.

## The Big Idea

> **Nesting means one structure inside another. An `if` inside a `for` is an inspector standing beside the conveyor belt — a clicker counter in one hand, checking every tile that passes.**

## The Mental Picture: The Quality-Control Inspector

Bring Lesson 3's conveyor belt back — tiles rolling past, one per lap. Now plant a **quality-control inspector** beside the belt, with two pieces of equipment:

- A **clipboard question** — an `if` from Lesson 5: "does this tile match what I'm looking for?"
- A **clicker counter** in his pocket — an accumulator from Lesson 4, starting at zero: `count = 0`.

The belt starts. For every single tile, the inspector asks his question. If the answer is **True**, his hand (the indented line under the `if`) does its work: click the counter, or snap the tile onto a "good parts" necklace. If **False**, the tile just rolls past.

That is the whole picture: **a loop (Lesson 3) + a decision (Lesson 5) + an accumulator (Lesson 4) — all on the same belt.** Nothing new is being invented; the three machines you already own are being stacked.

## The Indentation Staircase

Nesting is written with levels of indentation, and each level has an exact meaning:

```python
word = 'apple'
count = 0
for letter in word:
    if letter == 'p':
        count = count + 1
print(count)
```

| Level | Indentation | Lives inside | When it runs |
|---|---|---|---|
| **Level 0** — left wall | 0 spaces | nothing (main program) | once, top to bottom |
| **Level 1** | 4 spaces | inside `for` | **once per tile**, every lap |
| **Level 2** | 8 spaces | inside `if` (which is inside `for`) | only when **in a lap AND the question is True** |

The staircase is the grown-up form of Lesson 3's left-wall rule: *every line starts at 0 spaces unless it sits inside a colon block — one indent deeper per colon it lives under.*

Moving a single line between levels changes **when it runs**. Same characters, different indent, different program. (In Lesson 4 you saw this with `built = ''`; here it returns with more power.)

## Pattern 1: Counting

Count how many tiles say `p` in `'apple'`. The inspector's question: `letter == 'p'`; the clicker: `count = count + 1`.

Lap-by-lap trace:

| Lap | `letter` | `letter == 'p'`? | `count` after the lap |
|---|---|---|---|
| start | — | — | `0` |
| 1 | `a` | `False` | `0` |
| 2 | `p` | `True` → click | `1` |
| 3 | `p` | `True` → click | `2` |
| 4 | `l` | `False` | `2` |
| 5 | `e` | `False` | `2` |

Then, **back at Level 0**, `print(count)` runs once, after the belt empties:

```
2
```

Note *where* the clicker line sits: Level 2, inside the `if`. If it were Level 1 (outside the `if`, inside the `for`), it would click on every tile and print `5`. The counting power comes from the nesting.

## Pattern 2: Filtering

Keep only the good tiles and throw the rest away. The hyphen filter: clean up `'h-e-y'` into `'hey'`.

```python
clean = ''
for char in 'h-e-y':
    if char != '-':
        clean = clean + char
print(clean)
```

The inspector's question is now a mismatch slot from Lesson 6: `char != '-'` — "is this tile **not** a hyphen?" If True, snap it onto the Lesson 4 necklace:

| Lap | `char` | `!= '-'`? | `clean` becomes |
|---|---|---|---|
| 1 | `h` | `True` | `'h'` |
| 2 | `-` | `False` — rolls past | `'h'` |
| 3 | `e` | `True` | `'he'` |
| 4 | `-` | `False` | `'he'` |
| 5 | `y` | `True` | `'hey'` |

Output: `hey`. Filtering is just counting's twin: instead of *clicking* on a match, you *glue* on a match.

## The Real Bug From This Course

The count-`p`-in-`apple` program, first attempt:

```python
word = 'apple'
count = 0
for letter in word:
    if letter == 'p':
        count = count + 1
        print(count)      # BUG: Level 2, inside the if
```

Output: `1`, then `2` — a noisy running report instead of one clean answer. The megaphone (Lesson 3) was sitting **inside** the staircase at Level 2, so it shouted on every click.

The fix: move `print(count)` down the stairs to **Level 0** — past the `if`, past the `for` — so it runs once, after the belt empties, and prints the finished total. Same line, different level, different program. That is the entire lesson in one edit.

A style note caught along the way: name the loop variable for its **role** (`letter` — whatever tile happens to be passing), not for one example value (`P`). The belt carries every tile; the name should suit them all.

## Grown-Up Why: The Engine Room of Real Programs

Loop + Decision + Accumulator is the engine behind an enormous share of real work:

- **Counting:** "how many failed quality checks this week?" — loop over records, `if` the failure condition, click.
- **Filtering:** "give me only the unpaid invoices" — loop over records, `if` unpaid, keep.
- **Transforming:** every spreadsheet import, every log scan, every database sweep is this shape with different parts.

The other grown-up skill in this lesson is **reading** nested code. When you face any Python block, do not read it top-to-bottom blindly — walk the staircase: Level 0 lines run once; Level 1 lines repeat per lap; Level 2 lines fire per lap *and* per match. Indentation tells you *when*; that is why Python chose it as grammar (Lesson 3).

## Practice

Predict first, then run. Walk the staircase before answering.

**Challenge 1.** What does this print?

```python
clean = ''
for char in 'h-e-y':
    if char != '-':
        clean = clean + char
print(clean)
```

<details>
<summary>Hint</summary>

Which tiles pass the mismatch check — and what happens to the hyphens?
</details>

<details>
<summary>Show answer</summary>

`hey`. Hyphens fail `char != '-'` and roll past; `h`, `e`, `y` get glued onto the necklace in belt order.
</details>

**Challenge 2.** This program is meant to print the total count of `p` tiles — once, at the end. Instead it prints a noisy report. Fix it by moving exactly one line.

```python
word = 'apple'
count = 0
for letter in word:
    if letter == 'p':
        count = count + 1
        print(count)
```

<details>
<summary>Hint</summary>

At which staircase level should a "final answer" line live?
</details>

<details>
<summary>Show answer</summary>

Move `print(count)` to **Level 0** (no indent), after the loop:

```python
word = 'apple'
count = 0
for letter in word:
    if letter == 'p':
        count = count + 1
print(count)
```

Now it prints `2`, once, after the belt empties. Level 2 = shout on every click; Level 0 = announce the final answer.
</details>

**Challenge 3.** From scratch: count how many times `'p'` appears in `'apple'`, printing the total once.

<details>
<summary>Hint</summary>

Three machines: a belt (`for`), a clipboard (`if letter == 'p'`), a clicker (`count = 0` before; `count = count + 1` inside).
</details>

<details>
<summary>Show answer</summary>

```python
word = 'apple'
count = 0
for letter in word:
    if letter == 'p':
        count = count + 1
print(count)
```

Output: `2`. The full counting pattern: start the clicker at Level 0, click at Level 2, announce at Level 0.
</details>

## What's Next

So far every belt has carried a **string** — single letter tiles, one at a time. Real data usually comes in bigger pieces: whole names, whole prices, whole records. In [Lesson 8: Lists and Counting from Zero](08-lists-and-counting-from-zero.md), the belt starts carrying cubbies.
