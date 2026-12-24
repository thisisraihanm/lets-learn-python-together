'''Lesson 7 - Putting a Bouncer on the Conveyor Belt (Nesting).

Mental picture: a quality-control inspector with a clicker counter
(count = 0) standing beside the for loop conveyor belt.

The Indentation Staircase:
  Level 0 (0 spaces - left wall): main program flow
  Level 1 (4 spaces - inside for): runs for EVERY item
  Level 2 (8 spaces - inside if): runs only when inside the loop AND the
  condition is True

Grown-Up Why: Loop + Decision + Accumulator is the engine behind counting
(count = count + 1) and filtering (clean = clean + char when char != '-').
Indentation controls ownership. Good style: use general loop variable
names like 'letter' rather than specific letters like 'P'.

Run me with:  python lesson_07.py
'''

print('--- My Challenge Solutions ---')

# 1. Hyphen filter on 'h-e-y' -> 'hey'
text = 'h-e-y'
clean = ''
for char in text:
    if char != '-':          # Level 2: only when char is NOT '-'
        clean = clean + char
print(clean)                  # hey   (Level 0: once, after the loop)

# 2. Indentation bug I fixed: print(count) was inside the loop, printing on
#    every lap. Moving it back to Level 0 prints the total (2) ONCE at the end.

# 3. Counting 'p' in 'apple' -> prints 2:
word = 'apple'
count = 0
for letter in word:
    if letter == 'p':        # the bouncer on the conveyor belt
        count = count + 1    # the clicker counter (accumulator)
print(count)                  # 2
