# Lesson 1: Numbers vs. Text (Strings)

> Status: **[COMPLETED]** · Matching runnable file: [exercises/lesson_01.py](../exercises/lesson_01.py)

## Mental Picture: Counting Blocks vs. Letter Tiles

- **Counting Blocks (`int`)** — numbers, written without quotes like `5`, `10`.
- **Letter Tiles (`str`)** — text, wrapped in quotes like `'hello'` — and `'5'` is a letter tile, not a counting block.

## Core Concepts

`+` changes its job depending on the data types:

```python
5 + 3          # 8       (addition)
'5' + '3'      # '53'    (concatenation / gluing end-to-end)
'cat' + 'dog'  # 'catdog'  (Python never adds free spaces unless included inside the quotes)
5 + '3'        # TypeError (cannot mix counting blocks and letter tiles)
```

## Grown-Up Why

Python is **strongly typed**. Rather than guessing and causing silent bugs (like gluing a balance of 5 and '3' into '53'), Python crashes loudly right away to protect the programmer.

## My Challenge Solutions

1. `'10' + '20'` -> `'1020'`
2. `10 + 20` -> `30`
3. `'Hello' + ' ' + 'World'` — also learned `'Hello ' + 'World'` works, and spaces outside quotes around `+` are just for readability.
