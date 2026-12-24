# Lesson 1: Numbers vs. Text (Strings)

> **Course:** [Let's Learn Python Together](../README.md) — Lesson 1, start here
> **You need first:** nothing — this is the very first lesson
> **Runnable file:** [exercises/lesson_01.py](../exercises/lesson_01.py) — every example on this page, ready to run
> **Status:** published (taught and challenge-solved)

---

## What you'll learn

By the end of this lesson you will be able to:

1. Tell apart the two most common kinds of values in Python: **numbers** and **text**.
2. Predict what the `+` symbol will do in any situation — add, glue, or crash.
3. Explain why Python *refuses to guess* when you mix numbers with text.

## The Big Idea

> **Python treats numbers and text as completely different kinds of things — and the same symbol, `+`, changes its job depending on which kind it sees.**

## The Mental Picture: Counting Blocks vs. Letter Tiles

Imagine a playroom floor with two different kinds of toys.

**Counting blocks** — chunky wooden blocks, each holding a *number*. `5` is a block. `10` is a block. Blocks are written **without quotes**. Blocks are for doing math: put two blocks in Python's hands and it counts them.

**Letter tiles** — square tiles like Scrabble pieces, each holding characters. `'hello'` is a row of tiles. `'cat'` is a strip of three tiles. Tiles are written **inside quotes** — the quotes are how you tell Python "this is text, not math."

Now the part that trips almost every beginner:

`'5'` is **not** a counting block. It is a letter tile with the *character* `5` painted on it. It looks exactly like the number 5, but it is a piece of text — no different from `'a'` or `'?'`.

In Python's grown-up vocabulary:

- Counting blocks are called **integers** (`int` for short).
- Letter tiles are called **strings** (`str` for short) — a "string" of characters, like beads on a string.

## Watch `+` Change Its Job

The `+` symbol is honest: it always does the *sensible thing for the kind of values it sees*. Type this into a Python file and run it:

```python
print(5 + 3)
```

Output:

```
8
```

Two counting blocks — Python adds them.

```python
print('5' + '3')
```

Output:

```
53
```

Two letter tiles — there is no math to do with text, so `+` glues them end-to-end. The grown-up word for gluing is **concatenation**.

```python
print('cat' + 'dog')
```

Output:

```
catdog
```

Notice what did **not** happen: no space appeared. Python **never adds free spaces**. If you want a space, it must *be inside the quotes*: `'cat ' + 'dog'` gives `cat dog`.

### The one that crashes

```python
print(5 + '3')
```

This gives neither `8` nor `53`. Python refuses to guess:

```
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

A block and a tile cannot be stacked together — they are different kinds of things, and Python will not silently decide which one you meant.

The whole lesson in one table:

| Expression | Kinds of values | `+` does | Result |
|---|---|---|---|
| `5 + 3` | block + block | real math | `8` |
| `'5' + '3'` | tile + tile | glue | `'53'` |
| `'cat' + 'dog'` | tile + tile | glue | `'catdog'` |
| `5 + '3'` | block + tile | **crash** | `TypeError` |

*(Curious what `print()` is? It is the megaphone that shows a result on screen — you will meet it properly in [Lesson 3](03-print-and-for-loops.md).)*

## Grown-Up Why: Why Crash Instead of Guessing?

Python is a **strongly typed** language: every value has a definite kind, and Python checks kinds strictly instead of quietly converting between them.

Imagine a banking app: your balance is `5` (dollars), and somewhere a `'3'` typed into a text field sneaks into the calculation. A language that *guesses* might glue them into the string `'53'` — and now your 8-dollar balance reads as 53, with **no error anywhere**. Silent bugs like that are the hardest kind to find, because nothing crashes; the program simply lies.

Python's choice is the opposite: crash **immediately, loudly, at the exact line**. It feels annoying in the moment — but the bug never gets to hide. Beginners experience this crash as failure; experienced programmers experience it as Python watching their back.

## Bugs and "Aha!" Moments From This Course

This course is learned in public, and every lesson keeps the *real* traps a real beginner hit. From this lesson:

- **"Aha!" — `+` changes its job depending on the data types.** `5 + 3` gives `8`, but `'5' + '3'` gives `'53'`. Same symbol; the values decide.
- **"Aha!" — quotes make all the difference.** `'10' + '20'` is `'1020'`, not `30`. If you ever see a weird glued-together number, look for quotes.
- **"Aha!" — `'cat' + 'dog'` is `'catdog'`.** Python never adds spaces unless you put them inside the quotes.
- **"Aha!" — the crash is on purpose.** Python is strongly typed *by design*: it crashes loudly right away instead of guessing and causing silent bugs.

## Practice

Do these **without running the code first**. Predict, write your answer down, *then* run and check. That predict-then-verify habit is the single fastest way to build real programming skill.

**Challenge 1.** What does `'10' + '20'` give?

<details>
<summary>Hint</summary>

Are those numbers — or characters inside quotes?
</details>

<details>
<summary>Show answer</summary>

`'1020'`. Both are strings (letter tiles), so `+` glues them end-to-end. The quotes turn math into glue.
</details>

**Challenge 2.** What does `10 + 20` give?

<details>
<summary>Hint</summary>

Same two numbers as Challenge 1 — but look closely at the quotes.
</details>

<details>
<summary>Show answer</summary>

`30`. No quotes means two counting blocks, so `+` does real addition.
</details>

**Challenge 3.** Using `+`, build the text `Hello World` from three pieces. (There is a sneaky space problem waiting.)

<details>
<summary>Hint</summary>

`'Hello' + 'World'` gives you `HelloWorld` — Python never adds free spaces. Where could a space come from?
</details>

<details>
<summary>Show answer</summary>

```python
print('Hello' + ' ' + 'World')
```

The space is itself a piece of text: a one-character string `' '`. You can also put the space inside a word — `'Hello ' + 'World'` works just as well.

Bonus: spaces *outside* the quotes (the gaps around `+`) are just for human readability. Python never sees them.
</details>

## What's Next

Values now sit on the table in front of you — but you have no way to *name* them and reuse them. In [Lesson 2: Variables — Sticky Name Tags](02-variables-sticky-name-tags.md), you will stick name tags on values so Python can find them again later.
