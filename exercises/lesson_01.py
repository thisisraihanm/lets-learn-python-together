'''Lesson 1 - Numbers vs. Text (Strings).

Mental picture: Counting Blocks (int, written without quotes like 5, 10)
vs. Letter Tiles (str, wrapped in quotes like 'hello', '5').

Run me with:  python lesson_01.py
'''

# + changes its job depending on the data types:
print(5 + 3)            # 8       (addition)
print('5' + '3')        # 53      (concatenation / gluing end-to-end)
print('cat' + 'dog')    # catdog  (Python never adds free spaces unless included inside quotes)

# Mixing counting blocks and letter tiles crashes LOUDLY (strong typing).
# Uncomment to see the TypeError for yourself:
# print(5 + '3')        # TypeError (cannot mix counting blocks and letter tiles)

print('--- My Challenge Solutions ---')

# 1. '10' + '20' -> '1020'
print('10' + '20')

# 2. 10 + 20 -> 30
print(10 + 20)

# 3. 'Hello' + ' ' + 'World'
#    (also learned: 'Hello ' + 'World' works, and spaces outside quotes
#     around + are just for readability)
print('Hello' + ' ' + 'World')
