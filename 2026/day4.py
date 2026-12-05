"""
Brainstorming:

Are there general cases that each barcode can be sorted into?
    - case 1: all '?' --> convert all to r
    - case 2: all filled in --> find shortest string pattern
    - case 3: all '?' except 1 --> convert all to whatever the letter is
    - case 4: starts and ends with '?'
    - case 5: starts and ends with a color
    - case 6: starts with a color
    - case 7: ends with a color

^^^ I think that's too many cases
Actual colors don't matter, all that matters is the LENGTH
    - find the shortest length of the code that works and test it at every position,
      increasing the length whenever it fails

*** Had to use Reddit for help on this one :(
"""

def slot_ok(barcode, n, start):
    spots = barcode[start::n]
    known = [color for color in spots if color in "roygbv"]
    if len(set(known)) <= 1:
        return True
    return False

def fewest_instructions(barcode):
    for n in range(1, len(barcode) + 1):
        if all(slot_ok(barcode, n, start) for start in range(n)) is True:
            return n
    return len(barcode)

# Answer to part 1
total = 0
with open("2026/day4_input.txt") as f:
    for line in f:
        line = line.strip()
        if line:
            total += fewest_instructions(line)
print(total)

# Answer to part 2
with open("2026/day4_input.txt") as f2:
    text = f2.read()
    barcode = text.replace("\n", "")

print(fewest_instructions(barcode))



