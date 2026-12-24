'''Lesson 3 - print() and for Loops (The Conveyor Belt).

Mental picture: print() is a megaphone that hits the 'Enter' key after
every call. A for loop is a robot standing beside a conveyor belt of
tiles, picking them up one by one.

Rules of the belt:
- The loop header ends with a colon:  for letter in word:
- Indented lines (4 spaces) belong inside the loop - they repeat for every tile.
- Un-indented lines (back at the left wall) run once after the loop finishes.

Run me with:  python lesson_03.py
'''

# Real beginner bug I hit: two separate print() calls inside the loop
# (print(char), then print('...')) put each output on its OWN line:
#   S
#   ...
# 'Aha!' fix: combine them inside ONE print(char + '...') so each pair
# stays on the same line: S... U... N...

name = 'SUN'
for char in name:
    print(char + '...')     # Level 1 (4 spaces): inside the loop, every tile

print('Loop finished!')      # Level 0 (left wall): runs ONCE, after the loop

print('--- My Challenge Solutions ---')

# 1. Trace: for char in 'HI': print(char + '!')  ->  H!  I!
for char in 'HI':
    print(char + '!')

# 2. An INDENTED print('Done') runs 3 times (once per letter of 'CAT'),
#    each on a new line:
for letter in 'CAT':
    print('Done')

# 3. My final code is the main program at the top (the 'SUN' loop).
