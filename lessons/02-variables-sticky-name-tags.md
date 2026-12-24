# Lesson 2: Variables (Sticky Name Tags)

> **Course:** [Let's Learn Python Together](../README.md) — Lesson 2
> **You need first:** [Lesson 1: Numbers vs. Text (Strings)](01-numbers-vs-strings.md)
> **Runnable file:** [exercises/lesson_02.py](../exercises/lesson_02.py) — every example on this page, ready to run
> **Status:** published (taught and challenge-solved)

---

## What you'll learn

By the end of this lesson you will be able to:

1. Store values under names you choose — and reuse them later.
2. Read the `=` sign correctly: it is an *action*, not math equality.
3. Trace exactly what happens when a variable is reassigned.

## The Big Idea

> **A variable is a sticky name tag slapped onto a value — not a box holding it. Reassigning the variable peels the tag off one value and sticks it onto another.**

## The Mental Picture: Sticky Name Tags

Imagine a big table. Values sit on the table: `10`, `'cat'`, `250`. Next to the table, a stack of blank sticky name tags.

When you write:

```python
score = 10
```

you are doing two things: writing `score` on a tag, and slapping that tag onto the value `10` sitting on the table.

From now on, whenever you say `score`, Python — your tireless assistant — scans the table for the tag `score` and brings back whatever it is stuck to.

Now the important part:

```python
score = 99
```

This does **not** erase the `10`, and it does not open a "score box" and swap the contents. It **peels the `score` tag off `10` and sticks it onto `99`**. The old `10` is still sitting right there on the table (until Python tidies it away — more on that in Grown-Up Why).

Why does this picture matter so much? Because the popular "variables are boxes" picture predicts the *wrong thing* in some situations you will meet in this lesson's practice. Tags on a table predict the right thing every time.

## The `=` Sign Is an Order, Not a Question

In math class, `=` means "is equal to". In Python, `=` means **"make it so"**. It is an instruction, and Python follows it in a strict two-step order:

1. **Solve the right side first** — completely, down to a single value.
2. **Move the name tag** — peel the left-hand name off whatever it is stuck to, stick it onto the result.

That two-step order is why this strange-looking line works perfectly:

```python
score = score + 5
```

Read it as Python does, with `score = 10` already on the table:

| Step | What happens | Result |
|---|---|---|
| 1 | Solve the right side: `score + 5` → `10 + 5` | `15` |
| 2 | Peel the `score` tag off `10`, stick it on `15` | `score` now names `15` |

The line never means "15 equals 10 plus 5" as math. It means: "compute `score + 5`, then *call the answer* `score`."

And if `=` is the *order* ("make it so"), what is the *question* ("are they equal?")? That is `==`, two equals signs — arriving in [Lesson 5](05-making-decisions-if-else.md). Keeping the two apart will save you from one of the most famous bugs in programming history (told there).

## Case Matters

Python treats names as exactly what you typed, capital for capital:

- `coins`, `Coins`, and `COINS` are **three different name tags**.

Misspell or mis-capitalize a name and Python acts as if the tag does not exist — usually a `NameError`. The grown-up style for multi-word names is all lowercase with underscores: `player_score`, `total_price`.

## Watch It Run

Type these four lines into a file and predict the output *before* running:

```python
x = 4
y = x
x = 10
print(y)
```

Trace with the tag picture:

1. `x = 4` — stick tag `x` on `4`.
2. `y = x` — solve the right side: `x` brings `4`. So now: stick tag `y` on `4`. **Two tags now sit on the same value.**
3. `x = 10` — peel *only* the `x` tag and stick it on `10`.
4. `print(y)` — `y` still hangs on `4`.

Output:

```
4
```

A "box" picture would suggest `y` copied a box that later changed — and you might guess `10`. The tag picture gets it right: `4`.

The workhorse line, with a running total:

```python
coins = 50
coins = coins + 25
print(coins)
```

Output: `75`. Right side solved first (`50 + 25` → `75`), then the tag moves.

Variables work with strings too — and they plug straight into Lesson 1's gluing:

```python
pet = 'cat'
sentence = 'My pet is a ' + pet
print(sentence)
```

Output: `My pet is a cat`. The right side ` 'My pet is a ' + pet` glues the two letter tiles together (remember: the space lives *inside* the quotes), and only then does the tag `sentence` get stuck on the finished string.

## Grown-Up Why: The Tag Picture Is the Real One

The name-tag picture is not a simplification for kids — it is a *more accurate* model of how Python actually manages memory than "boxes" is.

- **`b = a` does not copy.** It sticks a second name tag onto the *same* value. One value, two tags.
- **Reassigning one name does not touch the other.** `a = 99` moves only `a`'s tag. `b` still names the original value.
- **Python cleans up automatically.** A value whose last name tag is peeled off is swept away by **garbage collection** — you never manage memory by hand, and you never get "left-over garbage" from old values.

This is called the *names-and-objects model*, and it stays true for the rest of your Python life — right up to the day it explains a genuinely confusing bug with mutable objects, years from now.

## Bugs and "Aha!" Moments From This Course

- **"Aha!" — `=` is assignment (an action), not math equality.** `score = score + 5` works cleanly because Python solves the right side first, then re-sticks the name tag.
- **"Aha!" — name tags match Python's real memory model.** `b = a` puts two name tags on the same value; reassigning `a = 99` moves only `a`'s tag.
- **Noted:** Python is case-sensitive — `coins` and `Coins` are separate name tags.

## Practice

Predict first, write your answer down, *then* run. The trace is the skill.

**Challenge 1.** What does this print?

```python
x = 4
y = x
x = 10
print(y)
```

<details>
<summary>Hint</summary>

Follow one tag at a time. When `y = x` runs, what single value does the right side bring back?
</details>

<details>
<summary>Show answer</summary>

`4`. `y = x` sticks `y` onto the value `4` (not onto `x` the tag). Later `x = 10` moves only `x`'s tag; `y` still hangs on `4`.
</details>

**Challenge 2.** What does this print?

```python
coins = 50
coins = coins + 25
print(coins)
```

<details>
<summary>Hint</summary>

Two-step order: solve the right side first, then move the tag.
</details>

<details>
<summary>Show answer</summary>

`75`. The right side becomes `50 + 25 = 75`, and only then does the `coins` tag move onto `75`.
</details>

**Challenge 3.** Build the sentence `My pet is a cat` using a variable for the pet, plus one `print()`.

<details>
<summary>Hint</summary>

Gluing from Lesson 1 — and remember where the space has to live.
</details>

<details>
<summary>Show answer</summary>

```python
pet = 'cat'
sentence = 'My pet is a ' + pet
print(sentence)
```

The space before the closing quote is what keeps `a` and `cat` from crashing together into `My pet is acat`.
</details>

## What's Next

You can name values now — but every line still runs once and then vanishes. In [Lesson 3: print() and for Loops — The Conveyor Belt](03-print-and-for-loops.md), you will make the computer repeat work: a megaphone, a conveyor belt, and a robot that never gets tired.
