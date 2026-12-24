# Lesson 9: Changing Lists (Swapping and .append())

> **Course:** [Let's Learn Python Together](../README.md) — Lesson 9
> **You need first:** [Lesson 8: Lists and Counting from Zero](08-lists-and-counting-from-zero.md)
> **Runnable file:** [exercises/lesson_09.py](../exercises/lesson_09.py) — every example on this page, ready to run
> **Status:** in progress — taught, challenge not yet answered. This course is learned in public: the author's challenge answers land in [PROGRESS.md](../PROGRESS.md) and this file after the next tutor session.

---

## What you'll learn

By the end of this lesson you will be able to:

1. Replace the contents of one cubby — change a list item **in place**.
2. Snap a brand-new cubby onto the end of a list with `.append()`.
3. Build a completely new list inside a loop, starting from an empty list.
4. Dodge the **#1 `.append()` trap** — a bug so common it deserves a poster.

## The Big Idea

> **A list is an expandable cubby shelf: swap the contents of any cubby, or snap a brand-new cubby onto the right end — the shelf itself stays one shelf.**

## The Mental Picture: The Expandable Cubby Shelf

Lesson 8's shelf was wooden and fixed. Upgrade it: a **plastic modular cubby shelf**, the kind where you can pop a new cubby onto the right end whenever you need one.

Two completely different moves, and the whole lesson lives in telling them apart:

- **Swap** — reach into an *existing* cubby and change what sits inside it. The shelf does not grow; the contents change.
- **Append** — snap a *brand-new* cubby onto the right end, with your item inside. The shelf grows by one.

## Move 1: Swapping — Update a Cubby In Place

```python
bag = ['apple', 'banana']
bag[1] = 'mango'
print(bag)
```

Output:

```
['apple', 'mango']
```

Read `bag[1] = 'mango'` slowly, with everything you already own:

- `bag[1]` is Lesson 8's teleport: cubby number 1 of `bag` — currently holding `'banana'`.
- The `=` is Lesson 2's order: **make it so**. But here the name tag is not being moved — a *cubby's contents* are being replaced.
- The shelf never grows. Cubby 1 still exists, same spot, same number — different stuff inside.

That is why this is called changing the list **in place**: same shelf, same cubbies, one updated resident.

## Move 2: Appending — Snapping On a New Cubby

```python
bag.append('cookie')
print(bag)
```

Output:

```
['apple', 'mango', 'cookie']
```

A brand-new cubby appeared at the right end, holding `'cookie'`. No index needed — append always means "the end".

The dot is new, so give it a name: `.append()` is a **method** — a built-in tool that a value carries around with it, called by writing a dot after the value. Read it as a full sentence:

> *"`bag`, take this `'cookie'` and snap it onto your right end."*

The list is doing its own growing, using a tool Python gave it. You have secretly used methods already — `print()` is a tool too, just one that lives outside any value. `.append()` is the first tool that lives *on* a value, and more dots are coming in your Python future.

## Combining: Building a New List from an Empty One

Now the three previous lessons snap together. Task: take `[1, 2, 3]` and produce a new list where every number gained `+10`.

```python
nums = [1, 2, 3]
bigger = []
for number in nums:
    bigger.append(number + 10)
print(bigger)
```

Output:

```
[11, 12, 13]
```

Recognize every piece:

| Piece | From | Job here |
|---|---|---|
| `bigger = []` | Lesson 4 — start empty | an empty shelf: a list with zero cubbies |
| `for number in nums:` | Lesson 8 — the cubby belt | one whole item per lap |
| `number + 10` | Lesson 8 — use the item | compute each new value |
| `bigger.append(...)` | this lesson | snap it onto the new shelf |

| Lap | `number` | Appended | `bigger` becomes |
|---|---|---|---|
| 1 | `1` | `11` | `[11]` |
| 2 | `2` | `12` | `[11, 12]` |
| 3 | `3` | `13` | `[11, 12, 13]` |

This is the Lesson 4 snowball pattern — start empty, grow inside, use after — rebuilt for lists. It is one of the most-written patterns in all of Python.

## Grown-Up Why: Clay vs. Stone

Why can you edit a list in place, but when Lesson 4 "grew" a string, it secretly made a whole new one every lap? One word: **mutability**.

- **Lists are mutable** — clay. You can reshape a clay shelf in place: swap a cubby's contents, snap on new cubbies. Change the thing itself.
- **Strings are immutable** — stone. You cannot carve into a string: this crashes —

```python
name = 'CAT'
name[0] = 'B'
```

```
TypeError: 'str' object does not support item assignment
```

— exactly the loud no-guessing crash from Lesson 1. A stone tile cannot be edited; if you want `BAT`, you build a new string (`'B' + name[1:]` — coming in a later lesson). That is why the Lesson 4 snowball *built a fresh necklace each lap* instead of editing one.

Why design strings as stone? Predictability: text is used as record-keeping — IDs, names, log lines. Making it un-editable means the string you handed to another part of the program can never be quietly changed behind your back. Lists, by contrast, exist to be *worked* — sorted, filtered, appended — so they are clay on purpose.

## The #1 .append() Trap (Read This Twice)

Here is the most famous list bug in the beginner world. It bit this course too — that is why the section exists.

```python
scores = [10, 20]
scores = scores.append(30)    # BUG
print(scores)
```

Output:

```
None
```

The scores are **gone** — `print` shows `None` instead of a list. What happened?

1. `.append()` did its job perfectly: it changed the list in place and added `30`. The list really is `[10, 20, 30]` now.
2. **But `.append()` hands back `None`** — Python's word for "nothing to report; I did my work in place, I have no result to give you."
3. The `=` from Lesson 2 then obeyed you anyway: it peeled the `scores` tag off the list and stuck it onto the `None`.

The list still exists — somewhere on the table, freshly grown — but your name tag no longer points to it. You did not destroy the list; you destroyed *your way of reaching it*.

The fix is one of the smallest and most important habits in Python:

```python
scores = [10, 20]
scores.append(30)     # on its own line, no assignment
print(scores)
```

Output:

```
[10, 20, 30]
```

> **In-place tools get used in place. Write `scores.append(30)` on its own line — no `=`, ever.**

Why would Python make `.append()` return `None` instead of the list? Deliberate design: if `scores.append(30)` *returned* the updated list, programmers would naturally write `scores = scores.append(30)` all day — and then some tools (like the sorting tool `.sort()`, coming later) would cause terrible confusion about which list a tag points to. Returning `None` is Python loudly saying: *"the change already happened — do not catch anything, do not assign anything."* It turns a silent bug into an obvious one: the moment you print `None`, you know exactly where to look.

## Practice — Open Challenge

This course is learned in public, in order — so the author is doing these three challenges *right now*, and the answers are not published yet. Do them the same way: predict, write your answers down, run them. Compare with the author's answers once they land in [PROGRESS.md](../PROGRESS.md) after the next tutor session.

**Challenge 1.** Predict the output — walk it one line at a time:

```python
snacks = ['apple', 'nuts']
snacks[0] = 'mango'
snacks.append('cake')
print(snacks)
```

<details>
<summary>Hint</summary>

Two different moves happened: one swap, one append. Which cubby changed contents — and what got snapped onto the end?
</details>

**Challenge 2.** This program prints `None` instead of a list. Fix it so `print(scores)` outputs `[10, 20, 30]`:

```python
scores = [10, 20]
scores = scores.append(30)
print(scores)
```

<details>
<summary>Hint</summary>

The trap section above shows the exact shape of the fix — and explains why the bug happens. Say it in your own words before you type.
</details>

**Challenge 3.** Write a 4-line program that:

1. starts with `pets = ['dog', 'cat']`,
2. swaps `'cat'` to `'parrot'`,
3. appends `'turtle'`,
4. prints `pets`.

<details>
<summary>Hint</summary>

One swap (`pets[?] = ...` — check the Zero Rule for `'cat'`), one append on its own line, one print.
</details>

*No answer toggles here yet — that is what learning in public looks like. The author's answers, plus any new bugs and "aha!" moments they produce, arrive after the next tutor session. Come back and compare.*

## What's Next

Lists that grow and change on demand — the clay shelf is yours. Next up (taught soon, published as it is learned): more powers of the clay shelf, including tools that *sort*, *search*, and *remove* — plus what happens when two name tags point at the same shelf.
