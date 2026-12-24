# Lesson 5: Making Decisions (if, else, and ==)

> **Course:** [Let's Learn Python Together](../README.md) — Lesson 5
> **You need first:** [Lesson 4: Building Up Strings](04-building-strings-snowball-pattern.md)
> **Runnable file:** [exercises/lesson_05.py](../exercises/lesson_05.py) — every example on this page, ready to run
> **Status:** published (taught and challenge-solved)

---

## What you'll learn

By the end of this lesson you will be able to:

1. Ask strict yes-or-no questions in Python with `==`.
2. Make your program choose between two paths with `if` / `else`.
3. Never confuse `=` (one sign) with `==` (two signs) — and explain why they are separate.

## The Big Idea

> **An `if / else` is a bouncer standing at two doors, asking one strict Yes-or-No question. The answer picks the door — and exactly one of them opens.**

## The Mental Picture: The Bouncer at Two Doors

Picture a nightclub corridor that splits in two. A bouncer stands at the split, holding a clipboard with one question on it.

```python
weather = 'rain'
if weather == 'rain':
    print('Take an umbrella')
else:
    print('Wear sunglasses')
```

The bouncer's question is `weather == 'rain'` — in plain English: *"does the value named `weather` match `'rain`, exactly?"*

- If the answer is **True** (yes), the bouncer points to the **left door**: run the indented block under `if`, and skip the `else` block entirely.
- If the answer is **False** (no), he points to the **right door**: skip the `if` block, run the `else` block.

Either way, **exactly one door opens. Never both, never neither.** And here is the part people forget: after the chosen door's room, the corridor **merges back together**. Any line back at the left wall runs afterward, *regardless of which door opened*:

```python
print('Have a nice day!')   # runs no matter what — it is past the fork
```

## `==` Is a Question. `=` Is an Order.

From Lesson 2 you know `=` is an **order**: "stick this name tag on that value." An `if` needs the other thing — a **question**: "do these two values match?" That question is `==`, two equals signs.

```python
score = 10      # =  : an ORDER. Score is now 10. Done.
score == 10     # == : a QUESTION. Answer: True (nothing gets changed)
```

The question's answer is not shouted or printed — it is a **value** Python computes and hands to the `if`. The grown-up name for that kind of value: a **boolean** (`bool`).

- There are exactly two of them: `True` and `False`.
- **Capitalized, no quotes.** `true` (lowercase) does not exist. `'True'` (in quotes) is not a boolean — it is a five-character *string*, just like `'cat'`.

### Why case matters in comparisons

Strings are compared character by character, and a capital `C` is a different character from a lowercase `c` (different tile, different painting). So:

```python
'Cat' == 'cat'    # False — the first tiles do not match ('C' vs 'c')
```

This bites constantly when checking words a human typed: `'Cat'` and `'cat'` read the same to us but not to the bouncer.

## The Grammar of the Fork

```python
if weather == 'rain':      # line 1: the question, ends with a colon
    print('Take an umbrella')   # indented = this door's room
else:                       # line 3: the other door, ends with a colon
    print('Wear sunglasses')     # indented = that door's room
```

- Both `if ...:` and `else:` end with a **colon** — the same colon grammar as Lesson 3's `for`.
- **Indented lines belong to a door.** They run only when that door opens.
- **Un-indented lines are past the fork.** They run after, every time.

## Watch It Run

The full weather program, traced with `weather = 'rain'`:

| Line | What happens |
|---|---|
| `weather = 'rain'` | tag `weather` on `'rain'` |
| `if weather == 'rain':` | bouncer asks: `'rain' == 'rain'`? → `True` → left door |
| `print('Take an umbrella')` | runs (left door's room) |
| `else` block | **skipped entirely** |
| `print('Have a nice day!')` | past the fork → runs, always |

Output:

```
Take an umbrella
Have a nice day!
```

Change one character — `weather = 'sunny'` — and the bouncer's answer flips to `False`: the `else` room runs instead, and the last line still runs. One value, two possible journeys, same ending.

## The Real Bug From This Course

The task was to check whether a variable held `10`. First attempt:

```python
score = 10
if score = 10:        # BUG
    print('ten')
```

Python refuses to even start, with a `SyntaxError`. Why? Because `=` is an order ("re-stick the tag"), and an order is not an answer. The bouncer asked a question and got a command — nonsense, so the program halts before running anything.

The fix is the question mark of Python:

```python
if score == 10:
    print('ten')
```

The deeper "aha!": this error is a *gift*. In older languages (like C), `if (score = 10)` was legal — it silently **overwrote** `score` with `10` and then answered "true", no warning, no crash. Programmers lost days to that bug. Python makes the dangerous thing impossible to write silently.

And a second real catch from this lesson: checking `'Cat'` against `'cat'` — the words read the same, but the bouncer said **False** and the `else` door opened (`Not a match`). Character-by-character means capitalization is content.

## Grown-Up Why: Two Symbols on Purpose

- **`=` vs `==` is a design decision that protects you.** One symbol does the dangerous-but-useful thing (assign); a doubled symbol does the read-only thing (compare). The extra keystroke is the price of never silently overwriting a variable inside a question — one of the most notorious bugs in the history of programming.
- **Booleans are the atoms of decision.** Everything a computer "decides" — login correct, payment cleared, sensor above threshold — reduces to one `True`/`False` value. You now hold the atom.
- **Case-sensitivity in comparisons is not stubbornness.** The computer matches exact characters because that is the only unambiguous rule. Human rules ("they look the same") would be guesswork — and Python does not guess (Lesson 1).

## Practice

Predict first, then run. Then change one character and predict again — that is how doors teach.

**Challenge 1.** What does this print, and why?

```python
word = 'Cat'
if word == 'cat':
    print('Match!')
else:
    print('Not a match')
print('End')
```

<details>
<summary>Hint</summary>

Compare the two strings character by character, starting from the first character.
</details>

<details>
<summary>Show answer</summary>

```
Not a match
End
```

`'Cat' == 'cat'` is `False` (first tiles `'C'` vs `'c'` differ), so the `else` door opens. Then `'End'` is past the fork — it runs regardless.
</details>

**Challenge 2.** This program refuses to run. Find and fix the bug.

```python
score = 10
if score = 10:
    print('ten')
```

<details>
<summary>Hint</summary>

Inside a question, which symbol belongs — the order or the question?
</details>

<details>
<summary>Show answer</summary>

```python
if score == 10:
    print('ten')
```

`=` assigns; `==` asks. A condition needs a question, so `if score == 10:`.
</details>

**Challenge 3.** Write a weather checker: store `'rain'` in a variable; if it is raining print `Take an umbrella`, otherwise print `Wear sunglasses`; afterwards, print `Have a nice day!` — always.

<details>
<summary>Hint</summary>

Three grammar rules: colon after `if`, colon after `else`, and where does the "always" line sit?
</details>

<details>
<summary>Show answer</summary>

```python
weather = 'rain'
if weather == 'rain':
    print('Take an umbrella')
else:
    print('Wear sunglasses')
print('Have a nice day!')
```

Output: `Take an umbrella`, then `Have a nice day!`. The last line is at the left wall — past the fork — so it runs whichever door opened.
</details>

## What's Next

Two doors cover yes/no choices — but real life has *grades*: low battery, normal battery, full battery. In [Lesson 6: Multiple Doors — elif and New Comparisons](06-multiple-doors-elif-and-comparisons.md), the bouncer is replaced by a coin sorter with a whole row of slots.
