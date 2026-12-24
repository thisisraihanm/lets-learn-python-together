'''Lesson 9 - Changing Lists (Swapping and .append())   # Challenge In Progress

Mental picture: an expandable plastic cubby shelf - swap an item inside an
existing cubby (bag[1] = 'mango') or snap a new cubby onto the right end
(bag.append('cookie')).

Grown-Up Why:
- Lists are MUTABLE (clay - changed in place); strings are IMMUTABLE
  (stone - 'CAT'[0] = 'B' raises TypeError).
- The #1 .append() Trap: .append() changes the list in place AND returns
  None. Writing  scores = scores.append(30)  overwrites scores with None.
  Always write  scores.append(30)  on its own line.

Run me with:  python lesson_09.py
'''

# --- Lesson examples (from my tutor) ---

# Updating a cubby in place:  list[index] = new_value
bag = ['apple', 'banana']
bag[1] = 'mango'
print(bag)                      # ['apple', 'mango']

# .append() is a METHOD (a built-in tool called with a dot .)
bag.append('cookie')
print(bag)                      # ['apple', 'mango', 'cookie']

# Building a NEW list from an empty list inside a for loop:
nums = [1, 2, 3]
bigger = []
for number in nums:
    bigger.append(number + 10)
print(bigger)                   # [11, 12, 13]

# Strings are immutable - this would raise a TypeError:
# name = 'CAT'
# name[0] = 'B'                 # TypeError: 'str' object does not support item assignment

# The #1 .append() trap (kept visible on purpose):
tags = ['asset', 'ticket']
# tags = tags.append('license')   # BUG: .append() returns None, so tags becomes None!
tags.append('license')            # CORRECT: on its own line, no assignment
print(tags)                       # ['asset', 'ticket', 'license']

# --- Challenge In Progress ---
# My tutor's Lesson 9 challenge (I have NOT answered it yet - coming after
# my next tutor session):
#   1. Trace: snacks = ['apple', 'nuts'], snacks[0] = 'mango',
#      snacks.append('cake'), print(snacks)
#   2. Fix: scores = scores.append(30)  so that print(scores) -> [10, 20, 30]
#   3. Write a 4-line program: pets = ['dog', 'cat'], swap 'cat' to 'parrot',
#      append 'turtle', print(pets)
