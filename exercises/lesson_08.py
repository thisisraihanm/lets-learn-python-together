'''Lesson 8 - Lists and Counting from Zero (Numbered Cubbies).

Mental picture: a wooden shelf of numbered cubbies, written with square
brackets:  fruits = ['apple', 'banana', 'cherry']

The Zero Rule: counting starts at 0, not 1. An index is 'steps walked from
the starting door' - 0 steps to reach the 1st cubby. Stepping past the last
cubby (colors[3] on a 3-item list) crashes with an IndexError.

Grown-Up Why: under the hood, RAM stores slots back-to-back, so
start_spot + steps lets Python teleport straight to any index instantly.

Run me with:  python lesson_08.py
'''

fruits = ['apple', 'banana', 'cherry']

# Looping over a list hands you ONE WHOLE item per lap:
for fruit in fruits:
    print(fruit)          # apple, banana, cherry

# Indexing grabs one specific cubby:
print(fruits[0])          # apple (0 steps = the first cubby)

# Stepping past the last cubby crashes:
# print(fruits[3])        # IndexError!  A 3-item list only has cubbies 0, 1, 2

print('--- My Challenge Solutions ---')

# 1. pets[1] on ['dog', 'cat', 'fish'] -> cat
pets = ['dog', 'cat', 'fish']
print(pets[1])            # cat

# 2. Fixed print(colors[3]) -> print(colors[2]) to print 'blue'
colors = ['red', 'green', 'blue']
# print(colors[3])        # my original bug: IndexError (past the last cubby)
print(colors[2])          # blue

# 3. Final 3-line loop printing 6, 11, 16.
# Real beginner bug I hit: I reused the Lesson 7 counter (count = count + 1),
# which counted HOW MANY items were in the list (3) instead of using the
# loop variable. 'Aha!' fix: print number + 1 directly inside the loop.
nums = [5, 10, 15]
for number in nums:
    print(number + 1)      # 6, 11, 16
