# Lesson 5: Making Decisions (if, else, and ==)

> Status: **[COMPLETED]** · Matching runnable file: [exercises/lesson_05.py](../exercises/lesson_05.py)

## Mental Picture: The Bouncer at Two Doors

An `if / else` is a **bouncer standing at two doors**, asking a strict Yes (`True`) or No (`False`) question.

## Core Concepts

- `=` (order: "stick a name tag") vs `==` (question: "do these match?").
- **Booleans (`bool`):** only `True` or `False` — capitalized, no quotes.
- `if ...:` and `else:` both end with `:`; indented blocks belong to each door; lines back at the left wall run after the fork, regardless of which door opened.

## Grown-Up Why

Separating `=` and `==` prevents accidental variable overwrites inside conditions (a notorious bug in older languages). String comparison is **case-sensitive**: `'Cat' == 'cat'` is `False`.

## My Challenge Solutions

1. Caught a capitalization mismatch (`'Cat'` vs `'cat'`) -> printed `Not a match`, then `End`.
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
