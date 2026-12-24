'''Lesson 6 - Multiple Doors (elif) and New Comparisons.

Mental picture: a top-to-bottom coin sorter - a coin rolls past each
slot in order until it fits one, or falls into the else catch-all tray
at the bottom.

Grown-Up Why - the One-Door Rule: an if/elif/else chain enters AT MOST one
door and skips everything below once a True condition matches, so order
matters (e.g. check >= 90 before >= 50). Use stacked independent ifs only
when you intentionally want multiple doors to be able to open.

All 6 comparison operators: ==, != (not equal), >, <, >=, <=

Run me with:  python lesson_06.py
'''

print('--- My Challenge Solutions ---')

# 1. Trace: temp = 35 -> 'Hot'
#    (first True door wins, everything below is skipped)

# 2. Trace: color != 'red' with 'green' -> 'Go!'
#    (my trace, made runnable):
color = 'green'
if color != 'red':
    print('Go!')

# 3. Battery level checker:
battery = 15
if battery <= 20:
    print('Low battery')
elif battery <= 80:
    print('Normal')
else:
    print('Almost full')
