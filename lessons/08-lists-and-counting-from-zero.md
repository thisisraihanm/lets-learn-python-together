# Lesson 8: Lists and Counting from Zero (Numbered Cubbies)

> **Course:** [Let's Learn Python Together](../README.md) — Lesson 8
> **You need first:** [Lesson 7: Nesting (A Bouncer on the Conveyor Belt)](07-nesting-bouncer-on-the-conveyor-belt.md)
> **Runnable file:** [exercises/lesson_08.py](../exercises/lesson_08.py) — every example on this page, ready to run
> **Status:** published (taught and challenge-solved)

---

## What you'll learn

By the end of this lesson you will be able to:

1. Group many values into one **list** — and know exactly how it differs from a string.
2. Loop over a list, receiving **whole items** per lap, not single characters.
3. Grab any item instantly by its **index** — and understand why counting starts at 0.

## The Big Idea

> **A list is a wooden shelf of numbered cubbies, each holding one whole value. The first cubby is number 0 — and you can teleport straight to any cubby just by saying its number.**

## The Mental Picture: Numbered Cubbies

Up to now, every belt carried letter tiles — one character per tile. But real data comes in whole chunks: an employee's name, a ticket ID, a price. What you need is a shelf:

```python
fruits = ['apple', 'banana', 'cherry']
```

Picture a **wooden shelf of cubbies**, like the ones in a kindergarten hallway:

- The square brackets `[ ]` are the shelf's end walls.
- The commas separate the cubbies.
- Each cubby holds **one whole value** — and that value can be any type: a string, a number, even another list.
- Each cubby has a number painted beside it.

The shelf itself is one value, with one name tag (`fruits` — Lesson 2). That is the point: **one name, many things inside.**

### Looping over the shelf

```python
for fruit in fruits:
    print(fruit)
```

Same robot, same belt as Lesson 3 — but the belt now carries **whole cubbies**: one entire item per lap. Lap 1: the loop-variable tag `fruit` sticks to `'apple'`. Lap 2: `'banana'`. Lap 3: `'cherry'`. Output:

```
apple
banana
cherry
```

Notice: no characters are split out. `apple` arrived whole. That is the key difference between looping a string (tiles) and looping a list (cubbies) — and notice the loop variable name: `fruit` names the *role* ("whatever whole item is passing"), exactly the Lesson 7 style rule.

## Indexing: Teleporting to One Cubby

Looping sees everything; indexing grabs **one thing, instantly**:

```python
fruits[0]    # 'apple'   — cubby 0, the first one
fruits[1]    # 'banana'  — cubby 1, the second
fruits[2]    # 'cherry'  — cubby 2, the third
```

The square brackets after a name now mean *"cubby number"*: `fruits[1]` reads as "fruits, cubby 1". You can use that value like any value — print it, glue it, compare it.

### The Zero Rule

> **The first cubby is number 0, not 1. The second is 1. The last is (how many there are) minus 1.**

Why 0? Here is the picture that makes it click forever:

> **An index is not the cubby's name — it is the number of steps you walk from the starting door.**

Standing at the starting door, you walk **0 steps** to reach the first cubby (it is right there). Walk 1 step: second cubby. The index counts *distance*, like floors in much of Europe: the ground floor is 0, one flight up is 1.

### Stepping off the shelf

```python
colors = ['red', 'green', 'blue']
print(colors[3])
```

```
IndexError: list index out of range
```

There is no cubby 3 on a three-cubby shelf (they are numbered 0, 1, 2). `colors[3]` asks Python to teleport three steps past the door — off the end of the shelf — and Python crashes loudly instead of guessing, exactly like Lesson 1's `TypeError`. This off-by-one mistake is the classic beginner bug with lists; the Zero Rule is the cure.

## Watch It Run

Print each number in a list, plus 1:

```python
nums = [5, 10, 15]
for number in nums:
    print(number + 1)
```

Lap by lap: whole item `5` arrives → print `6`; `10` → `11`; `15` → `16`:

```
6
11
16
```

Note what did **not** happen: no `count` variable, no clicking. The loop variable `number` already *is* the cubby's content, so you can compute with it directly.

## The Real Bug From This Course

The task was exactly the program above — "print each number plus 1." The first attempt reached for the Lesson 7 counting machine, out of habit:

```python
nums = [5, 10, 15]
count = 0
for number in nums:
    count = count + 1
    print(count)
```

Output: `1`, `2`, `3` — the program proudly counted **how many items** were on the shelf, not the items themselves.

The "aha!": a clicker counts **laps**; here nobody asked for laps. The cubby already hands you its content in the loop variable — so use it:

```python
for number in nums:
    print(number + 1)
```

Lesson for your toolbox: when a list loop gives you `number`, you usually want `number` — the data. Reach for a separate counter **only when the count itself is the answer** (Lesson 7's `p`-counting), not when each item is.

## Grown-Up Why: The Zero Rule Buys You Teleportation

The index-as-steps picture is not just a teaching trick — it is what the machine physically does.

Inside your computer's memory (RAM), a list's values are stored **back-to-back, in a row** — genuinely like cubbies in a hallway. Python remembers only two things: where the row starts (the starting door), and how wide each slot is. To fetch item number `i`, it computes:

> **starting spot + (steps × slot width)**

One multiplication, one addition — and it lands exactly on cubby `i`, **in a single step, no matter how big the list is**. Item 2 or item 2 million: same instant teleport.

The price of this superpower is that the "name" of the first slot must be **0** — because it sits *zero* slots away from the starting door. That is why nearly every language on Earth (C, Java, JavaScript, Python) counts from zero: it is not to confuse beginners; it is how memory arithmetic stays instant. When you meet the Zero Rule, you are shaking hands with how the machine actually thinks.

## Practice

Predict first, then run. Draw the shelf and paint the cubby numbers on it.

**Challenge 1.** What does this print?

```python
pets = ['dog', 'cat', 'fish']
print(pets[1])
```

<details>
<summary>Hint</summary>

Paint the numbers: which cubby does the *first* item get?
</details>

<details>
<summary>Show answer</summary>

`cat`. The Zero Rule: `'dog'` sits in cubby **0**, so cubby **1** is `'cat'`.
</details>

**Challenge 2.** This program is meant to print `'blue'` but crashes instead. Find the bug.

```python
colors = ['red', 'green', 'blue']
print(colors[3])
```

<details>
<summary>Hint</summary>

A three-cubby shelf — what numbers are painted beside the cubbies?
</details>

<details>
<summary>Show answer</summary>

The shelf is numbered 0, 1, 2 — there is no cubby 3, so Python raises `IndexError`. The fix:

```python
print(colors[2])
```

Steps from the starting door: red is 0 steps, green is 1, blue is 2.
</details>

**Challenge 3.** Write a 3-line program that loops over `nums = [5, 10, 15]` and prints each number plus 1.

<details>
<summary>Hint</summary>

The loop variable *is* the whole number. Do you need a counter — or just the loop variable?
</details>

<details>
<summary>Show answer</summary>

```python
nums = [5, 10, 15]
for number in nums:
    print(number + 1)
```

Output: `6`, `11`, `16`. No clicker needed — the cubby hands you the content on each lap, and you use it directly.
</details>

## What's Next

So far you have only **read** from the shelf — `fruits[0]` looked, loops visited. But real programs also *change* the shelf: replace the contents of a cubby, add a brand-new cubby to the end. In [Lesson 9: Changing Lists — Swapping and .append()](09-changing-lists-swapping-and-append.md), the wooden shelf becomes expandable plastic.
