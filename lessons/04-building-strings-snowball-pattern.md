# Lesson 4: Building Up Strings (The Snowball Pattern)

> **Course:** [Let's Learn Python Together](../README.md) — Lesson 4
> **You need first:** [Lesson 3: print() and for Loops](03-print-and-for-loops.md)
> **Runnable file:** [exercises/lesson_04.py](../exercises/lesson_04.py) — every example on this page, ready to run
> **Status:** published (taught and challenge-solved)

---

## What you'll learn

By the end of this lesson you will be able to:

1. Keep and grow a result across loop laps — the **accumulator pattern**.
2. Choose deliberately: watch the result grow lap by lap, or see only the finished product.
3. Spot the #1 accumulator trap *before* it bites you.

## The Big Idea

> **Start with an empty string before the loop. Each lap, snap the new tile onto the end of what you have so far. After the belt empties, you are holding the finished result.**

## The Mental Picture: The Empty Necklace

You already know a string is named after beads on a string. So picture this:

Before the conveyor belt starts, the robot picks up a **necklace with zero beads on it** — the empty string `''`. (Two quote marks with nothing between them: a string that exists but holds no characters.)

Now the belt starts. On each lap (Lesson 3):

1. The next tile arrives — say `C`.
2. The robot snaps that tile onto the right end of the necklace.
3. On the next lap the necklace already reads `C`; tile `A` arrives, and it grows to `CA`; then `CAT`.

Lap by lap, the necklace grows — like a snowball rolling down a hill, picking up snow. One lap: one bead. The belt empties, and the robot holds `CAT` in its hand.

## The 3-Part Accumulator Pattern

Every program in this lesson has exactly three moving pieces:

```python
built = ''              # 1. START EMPTY — before the loop
for letter in 'CAT':    #    (the belt starts)
    built = built + letter   # 2. GROW IT — inside the loop
print(built)            # 3. SHOW IT — after the loop
```

| Part | Where it sits | Why |
|---|---|---|
| Start empty | **Before** the loop | The necklace must exist before the first tile arrives |
| Grow it | **Inside** the loop | Once per tile: `built = built + letter` |
| Show it | Inside **or** after the loop | Your choice — see below |

Watch it run with a lap-by-lap trace:

| Lap | `letter` | `built` before | After `built = built + letter` |
|---|---|---|---|
| 1 | `C` | `''` | `'C'` |
| 2 | `A` | `'C'` | `'CA'` |
| 3 | `T` | `'CA'` | `'CAT'` |

Then `print(built)` gives: `CAT`.

Read line 2 with Lesson 2 eyes: solve the right side first (`built + letter` → `'C' + 'A'` → `'CA'`), then move the `built` tag onto the new value. The tag gets re-stuck every lap — that is how the result *survives* from lap to lap.

### Where to print — a grown-up choice

Same three parts, one decision, two valid programs:

- **Print inside the loop** → you see every growth step: `C`, then `CA`, then `CAT`. Great while learning, or when you *want* a running report.
- **Print after the loop** → you see only the finished necklace: `CAT`. What most real programs want.

## The Traps (All Real, All From This Course)

**Trap 1 — the #1 accumulator bug: resetting inside the loop.**

```python
for letter in 'CAT':
    built = ''           # BUG: wipes the necklace on every lap
    built = built + letter
print(built)
```

This prints `T`, not `CAT`. The reset happens every lap: build `C`, wipe, build `A`, wipe, build `T`. Only the last lap survives. **Fix:** the `built = ''` line belongs **above** the loop, back at the left wall, where it runs once.

**Trap 2 — decorations go on every tile.**

Task: turn `'HI'` into `'HI-'` (a dash only at the end). First attempt:

```python
result = ''
for char in 'HI':
    result = result + char + '-'
print(result)
```

Output: `H-I-`. The dash got glued on **every** lap, because the gluing line runs once per tile. Think per-lap, not per-word: whatever is in the repeated line happens once per tile, and adding `'-'` there means a dash after every letter. There is no "add it just at the end" freebie — placement is everything.

**Trap 3 — symbols must wear quotes.**

To glue a star, you need the *text tile* `'*'` — with quotes. Write `built + letter + *` and Python sees a math multiplication symbol, not a star tile, and the program does not even start. Symbols outside quotes are math or grammar; symbols inside quotes are text.

**The Left-Wall Rule** (your permanent ruler for reading code):

> Every line starts at 0 spaces (the left wall) **unless** it sits inside a colon (`:`) block — then it is indented one level (4 spaces) deeper.

If a line is indented, ask: "which colon am I inside?" That is what owns it.

## Grown-Up Why: The Pattern That Powers Real Software

The accumulator pattern is one of the most-used ideas in all of programming:

- A **shopping cart total**: `total = 0` before the loop, add each price inside it.
- A **report builder**: start with `report = ''`, append one summary line per record.
- A **log counter**: start at 0, add 1 per matching event.

Different data (numbers, strings, counts), same three parts: start, grow, use. Once you can see "start empty / grow inside / use after", you can read a surprising slice of every business codebase ever written. In [Lesson 7](07-nesting-bouncer-on-the-conveyor-belt.md) this same pattern teams up with decisions to count and filter — the engine room of real programs.

## Practice

Predict first, then run. Every trap above is hiding in these.

**Challenge 1.** What does this print?

```python
result = ''
for char in 'HI':
    result = result + char + '-'
print(result)
```

<details>
<summary>Hint</summary>

The gluing line runs once per tile. Where does the dash go — after the word, or after each tile?
</details>

<details>
<summary>Show answer</summary>

`H-I-`. Lap 1: `'' + 'H' + '-'` → `H-`. Lap 2: `H-` + `'I'` + `'-'` → `H-I-`. Decorations inside the loop repeat on every lap.
</details>

**Challenge 2.** This program should print `DOG` but prints `G`. Find the bug and fix it.

```python
for letter in 'DOG':
    built = ''
    built = built + letter
print(built)
```

<details>
<summary>Hint</summary>

Which of the three parts is in the wrong place? Check each part against the 3-part table.
</details>

<details>
<summary>Show answer</summary>

The reset `built = ''` is **inside** the loop, so it wipes the necklace on every lap — only the last letter, `G`, survives. Move it above the loop so it runs once:

```python
built = ''
for letter in 'DOG':
    built = built + letter
print(built)
```

Now: `DOG`. This is the #1 accumulator trap in the wild.
</details>

**Challenge 3.** Write a 5-line program that turns `'SUN'` into `S*U*N*` (a star after every letter, including the last).

<details>
<summary>Hint</summary>

Three parts: start empty, grow inside, print after. And remember Trap 3 — the star needs quotes.
</details>

<details>
<summary>Show answer</summary>

```python
word = 'SUN'
result = ''
for letter in word:
    result = result + letter + '*'
print(result)
```

Output: `S*U*N*`. The star is a text tile (`'*'`), glued on every lap — and this time that is exactly what we want.
</details>

## What's Next

So far every program runs all its lines, every time, start to finish. Real programs need to **choose** — run this, skip that. In [Lesson 5: Making Decisions — if, else, and ==](05-making-decisions-if-else.md), a bouncer takes his post between two doors.
