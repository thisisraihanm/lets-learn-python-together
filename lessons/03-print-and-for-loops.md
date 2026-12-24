# Lesson 3: print() and for Loops (The Conveyor Belt)

> **Course:** [Let's Learn Python Together](../README.md) — Lesson 3
> **You need first:** [Lesson 2: Variables (Sticky Name Tags)](02-variables-sticky-name-tags.md)
> **Runnable file:** [exercises/lesson_03.py](../exercises/lesson_03.py) — every example on this page, ready to run
> **Status:** published (taught and challenge-solved)

---

## What you'll learn

By the end of this lesson you will be able to:

1. Show results on screen with `print()`.
2. Repeat an action for every character of a text — automatically — with a `for` loop.
3. Read indentation correctly: which lines repeat, and which run only once.

## The Big Idea

> **`print()` is a megaphone that presses Enter after every call. A `for` loop is a robot standing beside a conveyor belt of tiles, doing its job once per tile.**

## The Mental Picture: The Megaphone and the Conveyor Belt

**The megaphone (`print()`).** When you call `print('Hello')`, Python shouts `Hello` through a megaphone and then **hits the Enter key**. Every `print()` call ends with Enter — that is why each call gets its own fresh line. Want a blank line? Call `print()` with nothing inside.

**The conveyor belt (`for` loop).** Take the word `'CAT'` and lay its three letter tiles on a conveyor belt, in order. A robot stands beside the belt, waiting. The belt starts:

1. Tile `C` arrives. The robot picks it up, does its job on it, puts it down.
2. Tile `A` arrives. Same job again.
3. Tile `T` arrives. Same job again.
4. The belt is empty. The robot stops, and the program continues past the loop.

The robot never counts in advance, never asks how many tiles exist. It just does its job **once per tile** until the belt runs dry. That is the entire soul of a `for` loop.

## The Grammar of a Loop

```python
for letter in word:
    print(letter + '!')
```

Read the header aloud: *"for each letter in word, do this."* Three grammar rules:

- **The header ends with a colon (`:`).** Every line that belongs to the loop is announced by a colon.
- **Indented lines (4 spaces) belong to the loop.** They are the robot's job — repeated once per tile.
- **The first un-indented line is back at the "left wall."** It runs **once**, after the belt is empty.

And what is `letter`? Just an ordinary Lesson 2 name tag. On every lap, the robot peels the `letter` tag off the previous tile and sticks it onto the tile that just arrived. The loop variable is a name tag the robot moves, lap by lap. You may name it anything (`char`, `item`, `t`) — the name is yours; the moving is Python's.

## Watch It Run

```python
for char in 'HI':
    print(char + '!')
```

Trace it, lap by lap:

| Lap | Tile on the belt | `char + '!'` becomes | Printed |
|---|---|---|---|
| 1 | `'H'` | `'H!'` | `H!` |
| 2 | `'I'` | `'I!'` | `I!` |

Output:

```
H!
I!
```

Now watch where a line *sits* change what it does:

```python
for char in 'CAT':
    print(char)
    print('Done')
```

`print('Done')` is indented — it is inside the loop, so it runs on **every lap**: `C`, `Done`, `A`, `Done`, `T`, `Done`, each on its own line (the megaphone hits Enter every time). Move it back to the left wall:

```python
for char in 'CAT':
    print(char)
print('Done')
```

and it runs **once, after** the loop: `C`, `A`, `T`, `Done`.

The full program from this lesson, looping over a variable instead of a literal:

```python
name = 'SUN'
for char in name:
    print(char + '...')
```

Output:

```
S...
U...
N...
```

One belt, one robot, three laps.

## The Real Bug From This Course

The task: print each letter of `'SUN'` followed by `...` on the **same line** — `S...`, `U...`, `N...`. The first attempt:

```python
name = 'SUN'
for char in name:
    print(char)
    print('...')
```

Output:

```
S
...
U
...
N
...
```

Wrong — every letter ended up separated from its dots. Why? **The megaphone hits Enter after every single call.** Two `print()` calls means two lines, always.

The fix: keep the pair together **inside one megaphone blast** by gluing first, printing once:

```python
for char in name:
    print(char + '...')
```

"Aha!" — `print()` always ends the line. If two things belong on one line, they must arrive at the megaphone as **one** value (Lesson 1 gluing does the joining).

## Grown-Up Why: Indentation Is Python's Grammar

In most older languages, blocks of code are wrapped in symbols like `{ }` or keywords like `BEGIN ... END`. Python made a famous design choice: **the visual indentation is the grammar itself.** What your eyes see is guaranteed to be exactly what the computer executes — no braces to mismatch, no invisible brackets to hunt.

Two consequences worth keeping in your pocket:

1. **Indentation is never cosmetic in Python.** One wrong space can change what a program does. That sounds scary; in practice it means the shape of the code on screen *is* its meaning.
2. **The loop variable is a real variable.** When the loop ends, `char` still exists, still holding the last tile it saw. It is a name tag like any other — nothing magical.

## Practice

Predict first, then run. Loops are where prediction practice starts paying off big.

**Challenge 1.** What does this print?

```python
for char in 'HI':
    print(char + '!')
```

<details>
<summary>Hint</summary>

Two laps, two megaphone blasts. What is glued together on each lap?
</details>

<details>
<summary>Show answer</summary>

```
H!
I!
```

Lap 1: `'H' + '!'` → `H!`. Lap 2: `'I' + '!'` → `I!`. The megaphone hits Enter after each, so two lines.
</details>

**Challenge 2.** How many times does `print('Done')` run here — and what is the full output?

```python
for char in 'CAT':
    print('Done')
```

<details>
<summary>Hint</summary>

Count the tiles on the belt — not the lines inside the loop.
</details>

<details>
<summary>Show answer</summary>

It runs **3 times** (once per letter of `'CAT'`), each on its own line:

```
Done
Done
Done
```

The loop variable `char` is never used inside the body — that is legal; the robot simply repeats its job three times. An indented line repeats once per tile, whether or not it mentions the tile.
</details>

**Challenge 3.** Write a program that stores `'SUN'` in a variable and prints each letter followed by `...` on the same line (`S...`, `U...`, `N...`).

<details>
<summary>Hint</summary>

The bug section above solved this twice — gluing and one megaphone blast.
</details>

<details>
<summary>Show answer</summary>

```python
name = 'SUN'
for char in name:
    print(char + '...')
```

Key habit: glue **inside** the `print()`, never split across two `print()` calls, or the Enter key strikes between them.
</details>

## What's Next

Every result so far was shouted through the megaphone and then *lost*. What if you want to **keep** what the loop built — a whole word built up from tiles? In [Lesson 4: Building Up Strings — The Snowball Pattern](04-building-strings-snowball-pattern.md), the robot starts carrying a growing necklace.
