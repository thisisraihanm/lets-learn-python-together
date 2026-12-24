# PROGRESS — My Personal Learner Log

My actual answers, the real bugs I hit, and the "aha!" moments that fixed them. Full lesson notes (mental pictures, core concepts, "Grown-Up Why") live in [lessons/](lessons/) — this file is the honest, behind-the-scenes record.

Updated after every lesson, in learning order.

---

## Lesson 1 — Numbers vs. Text (Strings) — COMPLETED

**My challenge answers:**

1. `'10' + '20'` -> `'1020'` (gluing, not math)
2. `10 + 20` -> `30` (real addition)
3. `'Hello' + ' ' + 'World'` — and I learned `'Hello ' + 'World'` works too; spaces outside quotes around `+` are just for readability.

**Bugs and "aha!" moments:**

- "Aha!" — `+` changes its job depending on the data types: `5 + 3` -> `8` (addition), `'5' + '3'` -> `'53'` (gluing), `'cat' + 'dog'` -> `'catdog'` (Python never adds free spaces unless included inside the quotes), but `5 + '3'` -> `TypeError`.
- "Aha!" — Python is strongly typed on purpose: it crashes loudly right away instead of guessing and causing silent bugs (like gluing a balance of 5 and '3' into '53').

## Lesson 2 — Variables (Sticky Name Tags) — COMPLETED

**My challenge answers:**

1. Traced `x = 4`, `y = x`, `x = 10` -> `y` stays `4` (reassigning `x` moved only `x`'s name tag).
2. Traced `coins = 50`, `coins = coins + 25` -> `coins` becomes `75` (right side solved first, then the tag moves).
3. Built a string greeting with variables:

```python
pet = 'cat'
sentence = 'My pet is a ' + pet
```

**Bugs and "aha!" moments:**

- "Aha!" — `=` is assignment (an action), not math equality. `score = score + 5` works cleanly because Python solves the right side first, then re-sticks the name tag.
- "Aha!" — name tags match Python's real memory model: `b = a` puts two name tags on the same value; reassigning `a = 99` moves only `a`. Old values with zero name tags left are cleaned up automatically (garbage collection).
- Noted: Python is case-sensitive — `coins` and `Coins` are separate name tags.

## Lesson 3 — print() and for Loops (The Conveyor Belt) — COMPLETED

**My challenge answers:**

1. Traced `for char in 'HI': print(char + '!')` -> `H!`, `I!`.
2. Identified that an indented `print('Done')` runs 3 times (once per letter of `'CAT'`), each on a new line.
3. Final code:

```python
name = 'SUN'
for char in name:
    print(char + '...')
```

**Bugs and "aha!" moments:**

- Bug — two separate `print()` calls inside the loop (`print(char)` then `print('...')`) put each output on its own line (`S`, then `...`).
- Fix / "Aha!" — combine them inside one `print(char + '...')` so each pair stays on the same line (`S...`, `U...`, `N...`).
- "Aha!" — indentation is part of Python's grammar itself: what my eyes see is guaranteed to match what the computer executes.

## Lesson 4 — Building Up Strings (The Snowball Pattern) — COMPLETED

**My challenge answers:**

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

**Bugs and "aha!" moments:**

- Bug — adding `'-'` inside the loop (`result = result + char + '-'`) attaches a dash on every lap: `H-I-`, not `HI-`.
- "Aha!" — symbols like `*` must be in quotes (`'*'`) to be treated as text tiles rather than math multiplication.
- "Aha!" — the #1 beginner trap of the Accumulator Pattern: putting `built = ''` inside the loop wipes progress on every lap.
- "Aha!" — the Left-Wall Rule: every line starts at 0 spaces unless it sits inside a colon (`:`) block.

## Lesson 5 — Making Decisions (if, else, and ==) — COMPLETED

**My challenge answers:**

1. Caught the capitalization mismatch (`'Cat'` vs `'cat'`) -> printed `Not a match`, then `End`.
2. Fixed `if score = 10:` -> `if score == 10:`.
3. Weather check program (with bonus post-fork line):

```python
weather = 'rain'
if weather == 'rain':
    print('Take an umbrella')
else:
    print('Wear sunglasses')
print('Have a nice day!')
```

**Bugs and "aha!" moments:**

- Bug — writing `=` (one equals, an order) where I meant `==` (a question) inside a condition.
- "Aha!" — separating `=` and `==` prevents accidental variable overwrites inside conditions (a notorious bug in older languages).
- "Aha!" — string comparison is case-sensitive: `'Cat' == 'cat'` is `False`.

## Lesson 6 — Multiple Doors (elif and Comparisons) — COMPLETED

**My challenge answers:**

1. Traced `temp = 35` -> `Hot`.
2. Traced `color != 'red'` with `'green'` -> `Go!`.
3. Battery level checker:

```python
battery = 15
if battery <= 20:
    print('Low battery')
elif battery <= 80:
    print('Normal')
else:
    print('Almost full')
```

**Bugs and "aha!" moments:**

- "Aha!" — the One-Door Rule: an `if / elif / else` chain enters at most one door and skips everything below once a `True` condition matches — so order matters (check `>= 90` before `>= 50`).
- "Aha!" — use stacked independent `if` statements only when you intentionally want multiple doors to be able to open.

## Lesson 7 — Nesting (A Bouncer on the Conveyor Belt) — COMPLETED

**My challenge answers:**

1. Traced the hyphen filter on `'h-e-y'` -> `hey`.
2. Fixed the indentation bug by moving `print(count)` back to Level 0 so it prints `2` once at the end.
3. Counting `'p'` in `'apple'` -> prints `2`:

```python
word = 'apple'
count = 0
for letter in word:
    if letter == 'p':
        count = count + 1
print(count)
```

**Bugs and "aha!" moments:**

- Bug — `print(count)` was sitting inside the loop, printing on every lap instead of once at the end.
- "Aha!" — the Indentation Staircase: Level 0 (0 spaces) = main program flow; Level 1 (4 spaces) = runs for every item; Level 2 (8 spaces) = runs only when inside the loop AND the condition is `True`.
- "Aha!" — Loop + Decision + Accumulator is the engine behind counting and filtering.
- Style note — use general loop variable names like `letter` rather than specific letters like `P`.

## Lesson 8 — Lists and Counting from Zero (Numbered Cubbies) — COMPLETED

**My challenge answers:**

1. `pets[1]` on `['dog', 'cat', 'fish']` -> `cat`.
2. Fixed `print(colors[3])` -> `print(colors[2])` to print `'blue'`.
3. Final 3-line loop printing `6`, `11`, `16`:

```python
nums = [5, 10, 15]
for number in nums:
    print(number + 1)
```

**Bugs and "aha!" moments:**

- Bug — for "print each number plus 1", I initially reused the Lesson 7 counter (`count = count + 1`), which counted how many items were in the list (3) instead of using the loop variable `number`.
- Fix / "Aha!" — `print(number + 1)` directly inside the loop.
- "Aha!" — an index is "steps walked from the starting door": 0 steps to reach the 1st cubby. Under the hood, RAM stores slots back-to-back, so `start_spot + steps` lets Python teleport straight to any index instantly.
- "Aha!" — stepping past the last cubby (`colors[3]` on a 3-item list) crashes with an `IndexError` — the Zero Rule means counting starts at 0, not 1.

## Lesson 9 — Changing Lists (Swapping and .append()) — TAUGHT / IN PROGRESS

**What clicked so far (lesson taught):**

- Updating a cubby in place: `list[index] = new_value`.
- `.append()` is a method (a built-in tool called with a dot `.`) that snaps a new cubby onto the right end.
- Building a new list from an empty list (`bigger = []`) inside a `for` loop using `.append()`.
- Lists are mutable (clay — changed in place); strings are immutable (stone — `'CAT'[0] = 'B'` raises a `TypeError`).
- The #1 `.append()` trap: `.append()` modifies the list in place and returns `None`, so `scores = scores.append(30)` overwrites `scores` with `None`. Always write `scores.append(30)` on its own line.

**Pending challenge (from my tutor — not answered yet):**

1. Trace `snacks = ['apple', 'nuts']`, `snacks[0] = 'mango'`, `snacks.append('cake')`, `print(snacks)`.
2. Fix `scores = scores.append(30)` so `print(scores)` outputs `[10, 20, 30]`.
3. Write a 4-line program starting with `pets = ['dog', 'cat']`, swapping `'cat'` to `'parrot'`, appending `'turtle'`, and printing `pets`.

*Next entries: my Lesson 9 challenge answers, then Lesson 10 and beyond.*
