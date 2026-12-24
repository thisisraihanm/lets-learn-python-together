'''Lesson 2 - Variables (Sticky Name Tags).

Mental picture: sticky name tags slapped onto values sitting on a table.
= is assignment (an action), not math equality:
  (1) solve the right side first;
  (2) peel the left name tag off the old value and stick it onto the result.

Grown-Up Why: name tags match Python's real memory model better than
"boxes" - b = a puts two name tags on the SAME value; reassigning a moves
only a's tag; old values with zero name tags left are cleaned up
automatically (garbage collection).

Run me with:  python lesson_02.py
'''

score = 10
score = score + 5        # right side first (10 + 5), then re-stick the tag
print(score)             # 15

# Case-sensitive name tags: coins and Coins are separate tags.
coins = 50
Coins = 100
print(coins)             # 50
print(Coins)             # 100

# Two name tags, one value:
a = 7
b = a                    # 'a' and 'b' both tag the value 7
a = 99                   # moves only a's tag; b stays on 7
print(b)                 # 7

print('--- My Challenge Solutions ---')

# 1. Trace: x = 4, y = x, x = 10 -> y stays 4
x = 4
y = x
x = 10
print(y)                 # 4

# 2. Trace: coins = 50, coins = coins + 25 -> coins becomes 75
coins = 50
coins = coins + 25
print(coins)             # 75

# 3. Built a string greeting with variables:
pet = 'cat'
sentence = 'My pet is a ' + pet
print(sentence)          # My pet is a cat
