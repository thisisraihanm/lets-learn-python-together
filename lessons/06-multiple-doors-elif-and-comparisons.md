# Lesson 6: Multiple Doors (elif and Comparisons)

> **Course:** [Let's Learn Python Together](../README.md) — Lesson 6
> **You need first:** [Lesson 5: Making Decisions (if, else, and ==)](05-making-decisions-if-else.md)
> **Runnable file:** [exercises/lesson_06.py](../exercises/lesson_06.py) — every example on this page, ready to run
> **Status:** published (taught and challenge-solved)

---

## What you'll learn

By the end of this lesson you will be able to:

1. Choose between **three or more** paths with `elif` chains.
2. Ask all six comparison questions: `==`, `!=`, `>`, `<`, `>=`, `<=`.
3. Apply the **One-Door Rule** — and get the order of your questions right.

## The Big Idea

> **An `if / elif / else` chain is a top-to-bottom coin sorter: conditions are checked one by one from the top, and the moment one fits, everything below it is skipped.**

## The Mental Picture: The Coin Sorter

Forget two doors — picture a **coin-sorting machine**. You drop a coin in at the top. It rolls past a series of slots cut in the track, arranged from largest to smallest:

- A big coin rolls straight past the small slots and drops into the first big one it fits.
- The moment it drops, it is **in** — the machine does not keep checking the slots below.
- At the very bottom, past all slots, is a **catch-all tray**: anything that fit nowhere lands there.

Now translate:

```python
temp = 35
if temp >= 30:
    print('Hot')
elif temp >= 20:
    print('Warm')
else:
    print('Cool')
```

- Each `if` / `elif` line is **one slot** in the track.
- `elif` is short for **"else if"** — "if none of the above fit, try this one".
- The questions are tested **top to bottom**, exactly like slots in order.
- `else` is the **catch-all tray** at the bottom — no question, just "anything that got this far".

With `temp = 35`: slot 1 asks `35 >= 30` → `True` → `Hot` prints, and slots below are never even looked at.

## The Six Question Words

You own `==` from Lesson 5. Comparisons are the full vocabulary of questions, and all six produce `True` or `False`:

| Symbol | Reads as | Example | Answer |
|---|---|---|---|
| `==` | equal to | `10 == 10` | `True` |
| `!=` | **not** equal to | `'green' != 'red'` | `True` |
| `>` | greater than | `5 > 3` | `True` |
| `<` | less than | `5 < 3` | `False` |
| `>=` | greater than **or** equal | `30 >= 30` | `True` |
| `<=` | less than **or** equal | `15 <= 20` | `True` |

Two notes:

- `!=` is "the bouncer checks for a *mismatch*" — a slot for "anything except this".
- `>=` / `<=` include the boundary number itself: `temp >= 30` is true at exactly 30 too.

## The One-Door Rule

> **A whole `if / elif / else` chain opens at most ONE door. The first question that answers True wins, and every question below is skipped without being read.**

That single rule creates one huge consequence: **order matters.** Watch it fail:

```python
score = 95
if score >= 50:
    print('Pass')
elif score >= 90:
    print('Top marks')    # DEAD BRANCH: can never run
```

`95 >= 50` is `True`, so `Pass` prints and `>= 90` is never even asked. The wide slot caught the coin before the narrow slot ever saw it. **Put the narrow slots first:**

```python
score = 95
if score >= 90:
    print('Top marks')    # narrowest first
elif score >= 50:
    print('Pass')
```

Now `95` meets `>= 90` first → `Top marks`. Same conditions, better order, correct behavior. Sorting rule of thumb: **most specific / highest bar first, catch-all last.**

### When you *want* several doors to open

Stack **independent** `if` statements (each with its own colon block) when the checks are separate questions that may all be true:

```python
if temp > 30:
    print('Drink water')      # independent door
if humidity > 80:
    print('Stay in shade')   # a second, unrelated door
```

Two sorters, two coins. Use an `elif` **chain** when exactly one outcome should win; use stacked `if`s when each check deserves its own chance.

## Watch It Run

The battery checker from this lesson:

```python
battery = 15
if battery <= 20:
    print('Low battery')
elif battery <= 80:
    print('Normal')
else:
    print('Almost full')
```

Trace with `battery = 15`: slot 1 asks `15 <= 20` → `True` → `Low battery`. Slots below skipped — including the interesting question of whether it also happens to be `<= 80` (it is, but nobody asks).

Now re-trace with `battery = 50`: slot 1 → `50 <= 20` → `False`, coin rolls on. Slot 2 → `50 <= 80` → `True` → `Normal`. With `battery = 95`: first two slots say `False`, coin falls into the tray → `Almost full`.

Notice the order trick here: `<= 20` is the **narrowest** condition, checked first — exactly the wide-slot-last rule from the `score` example, applied correctly.

## Bugs and "Aha!" Moments From This Course

- **"Aha!" — the One-Door Rule.** A chain enters at most one door and skips everything below once a `True` matches — so **order matters** (check `>= 90` before `>= 50`).
- **"Aha!" — `elif` is not "another chance".** Learners often read `elif` as "and also check this". It is really "only if nothing above fit".
- **Noted:** use stacked independent `if`s only when you *intentionally* want multiple doors to be able to open.

## Practice

Predict first, then run. For every trace, ask: "which slot does the coin meet first?"

**Challenge 1.** What does this print?

```python
temp = 35
if temp >= 30:
    print('Hot')
elif temp >= 20:
    print('Warm')
else:
    print('Cool')
```

<details>
<summary>Hint</summary>

The coin is dropped at the top. Which is the first slot it fits?
</details>

<details>
<summary>Show answer</summary>

`Hot`. The first slot asks `35 >= 30` → `True`, so it prints `Hot` and the rest of the chain is skipped — `Warm` is never checked.
</details>

**Challenge 2.** What does this print?

```python
color = 'green'
if color != 'red':
    print('Go!')
else:
    print('Stop!')
```

<details>
<summary>Hint</summary>

`!=` is the mismatch slot: "is this **not** the named value?"
</details>

<details>
<summary>Show answer</summary>

`Go!`. `'green' != 'red'` → `True` (they are indeed different), so the `if` door opens.
</details>

**Challenge 3.** Write a battery-level checker: `<= 20` prints `Low battery`, `<= 80` prints `Normal`, anything above prints `Almost full`.

<details>
<summary>Hint</summary>

Three doors means `if` + `elif` + `else`. And remember which boundary must be checked first.
</details>

<details>
<summary>Show answer</summary>

```python
battery = 15
if battery <= 20:
    print('Low battery')
elif battery <= 80:
    print('Normal')
else:
    print('Almost full')
```

With `battery = 15` this prints `Low battery`. The narrowest band (`<= 20`) is checked first — if you checked `<= 80` first, every low battery would be mislabeled `Normal`, and the low slot would be dead.
</details>

## What's Next

You now have loops (Lesson 3) and decisions (Lessons 5-6) — as *separate* machines. The real power arrives when you put a bouncer **on** the conveyor belt: checking every tile, counting and filtering as the belt rolls. That is [Lesson 7: Nesting — a Bouncer on the Conveyor Belt](07-nesting-bouncer-on-the-conveyor-belt.md).
