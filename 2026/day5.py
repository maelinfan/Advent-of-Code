"""
Brainstorming:

- Buttons/functions
    - [A] --> just use append/replace
    - [*A] --> just multiply
    - [/A] --> just divide
    - [A -> B] --> use list comprehension
    - [oct] --> use oct() function
    - [bksp] --> pop function or slice?
- The biggest number I can have is 999 (or whatever the biggest [] number is)
- Make a list with all possible combinations, then compute those, then turn that into a set, then 
find the sum of the set
- Actually it's probably faster to turn it into a set and then compute

- Positioning also matters --> [9][*9][9] != [9][9][*9]
    - use permutations instead of combinations

[7] [*5] [1->9] [/3] [oct] [0->5] [9] [*9] [bksp]
"""

import re
import itertools
from collections import deque

with open("2026/day5_input.txt") as f:
    buttons = f.read().split()  # Will output ['[7]', '[*5]', ...]

# Answer to part 1
def compute(combo):
    display = '0'
    for button in combo:
        m = re.fullmatch(r"\[(\d)\]", button)
        if m:
            if display == '0':
                display = m.group(1)
            else:
                display += m.group(1)
            continue
        m = re.fullmatch(r"\[\*(\d)\]", button)
        if m:
            display = str(int(display) * int(m.group(1)))
            continue
        m = re.fullmatch(r"\[\/(\d)\]", button)
        if m:
            display = str(int(display) // int(m.group(1)))
            continue
        m = re.fullmatch(r"\[(\d)->(\d)\]", button)
        if m:
            display = display.replace(m.group(1), m.group(2))
            continue
        if button == '[oct]':
            display = oct(int(display))[2:]
            continue
        if button == '[bksp]':
            if display == '0':
                continue
            elif len(display) == 1:
                display = '0'
            else:
                display = display[:-1]
            continue
    return display

combos = set()

for n in range(4):
    for combo in itertools.product(buttons, repeat=n):
        combos.add(int(compute(combo)))

print(sum(combos))

# Answer to part 2
def compute2(display, button):
    old = display
    m = re.fullmatch(r"\[(\d)\]", button)
    if m:
        if display == '0':
            display = m.group(1)
        else:
            display += m.group(1)
    m = re.fullmatch(r"\[\*(\d)\]", button)
    if m:
        display = str(int(display) * int(m.group(1)))
    m = re.fullmatch(r"\[\/(\d)\]", button)
    if m:
        display = str(int(display) // int(m.group(1)))
    m = re.fullmatch(r"\[(\d)->(\d)\]", button)
    if m:
        display = display.replace(m.group(1), m.group(2))
    if button == '[oct]':
        display = oct(int(display))[2:]
    if button == '[bksp]':
        if display == '0':
            pass
        elif len(display) == 1:
            display = '0'
        else:
            display = display[:-1]
    if len(display) > 4:
        return old
    return display

found = {'0'}
todo = deque(['0'])

while todo:
    current = todo.popleft()
    for button in buttons:
        result = compute2(current, button)
        if result not in found:
            found.add(result)
            todo.append(result)

print(sum(int(value) for value in found))