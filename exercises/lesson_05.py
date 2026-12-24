'''Lesson 5 - Making Decisions (if, else, and ==).

Mental picture: a bouncer standing at two doors, asking a strict
Yes (True) or No (False) question.

Core ideas:
- = (one equals) is an ORDER: stick a name tag.
- == (two equals) is a QUESTION: do these match?
- Booleans (bool): only True or False - capitalized, no quotes.
- if ...: and else: both end with a colon; indented blocks belong to each
  door; lines back at the left wall run after the fork, regardless.

Run me with:  python lesson_05.py
'''

# String comparison is case-sensitive:
print('Cat' == 'cat')     # False

print('--- My Challenge Solutions ---')

# 1. Capitalization mismatch ('Cat' vs 'cat') -> printed 'Not a match', then 'End'.
#    (my trace, made runnable - the else door opens because 'Cat' != 'cat')
word_a = 'Cat'
word_b = 'cat'
if word_a == word_b:
    print('Match')
else:
    print('Not a match')
print('End')

# 2. The bug I fixed:  if score = 10:  ->  if score == 10:
#    (one = assigns; two == asks)
score = 10
if score == 10:
    print('Score is 10')

# 3. Weather check program (with bonus post-fork line):
weather = 'rain'
if weather == 'rain':
    print('Take an umbrella')
else:
    print('Wear sunglasses')
print('Have a nice day!')
