'''Lesson 4 - Building Up Strings (The Snowball Pattern).

Mental picture: start with an empty string necklace ('' - zero beads)
before the conveyor belt starts, and snap each tile onto it as it passes.

The 3-part Accumulator Pattern:
  1. Start empty BEFORE the loop:  built = ''
  2. Grow it INSIDE the loop:      built = built + letter
  3. Print inside the loop to see every step (C, CA, CAT),
     or after the loop to see only the finished result (CAT).

Run me with:  python lesson_04.py
'''

# Print INSIDE the loop: watch the snowball grow on every step:
built = ''
for letter in 'CAT':
    built = built + letter
    print(built)          # C  CA  CAT

# Print AFTER the loop: only the finished result:
built2 = ''
for letter in 'CAT':
    built2 = built2 + letter
print(built2)             # CAT

# Real beginner bugs I hit (kept visible on purpose):
# - Adding '-' INSIDE the loop (result = result + char + '-') attaches a
#   dash on every lap: H-I- , not HI-
# - Symbols like * must be in quotes ('*') to be treated as text tiles
#   rather than math multiplication.
# - The #1 trap: putting built = '' INSIDE the loop wipes progress every lap.
# - The Left-Wall Rule: every line starts at 0 spaces unless it sits inside
#   a colon (:) block.

print('--- My Challenge Solutions ---')

# 1. Traced a loop adding '-' to 'HI' -> H-I-
result = ''
for char in 'HI':
    result = result + char + '-'
print(result)             # H-I-

# 2. Fixed the reset bug by moving built = '' ABOVE for letter in 'DOG':
word = 'DOG'
fixed = ''
for letter in word:
    fixed = fixed + letter
print(fixed)              # DOG

# 3. Final 5-line program producing S*U*N*:
word = 'SUN'
result = ''
for letter in word:
    result = result + letter + '*'
print(result)             # S*U*N*
