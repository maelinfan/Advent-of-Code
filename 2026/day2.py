'''
Brainstorming:

Loop through the input program, keep a running total of how much distance traveled.
Keep track of current location.

roygbvroygbvroygbv

if current location is red:
    orange is dist 1
    yellow is dist 2
    green is dist 3
    .
    .
    .

if current location is orange:
    yellow is dist 1
    green is dist 2
    .
    .
    .
    red is dist 5

if current location is yellow:
    green is dist 1
    .
    .
    .
    red is dist 4
    orange is dist 5

^^^ based off this, maybe have cases (if statements) for each current location, 
    and then dictionaries within each one
'''

with open("2026/day2_input.txt") as input:
    program = input.read()

def total_distance(program):
    distance = 0
    currentLocation = "r"

    for char in program:
        if currentLocation == "r":
            r_distances = {
                "o": 1,
                "y": 2,
                "g": 3,
                "b": 4,
                "v": 5,
                "r": 6,
            }
            distance += r_distances[char]
        elif currentLocation == "o":
            o_distances = {
                "y": 1,
                "g": 2,
                "b": 3,
                "v": 4,
                "r": 5,
                "o": 6,
            }
            distance += o_distances[char]
        elif currentLocation == "y":
            y_distances = {
                "g": 1,
                "b": 2,
                "v": 3,
                "r": 4,
                "o": 5,
                "y": 6,
            }
            distance += y_distances[char]
        elif currentLocation == "g":
            g_distances = {
                "b": 1,
                "v": 2,
                "r": 3,
                "o": 4,
                "y": 5,
                "g": 6,
            }
            distance += g_distances[char]
        elif currentLocation == "b":
            b_distances = {
                "v": 1,
                "r": 2,
                "o": 3,
                "y": 4,
                "g": 5,
                "b": 6,
            }
            distance += b_distances[char]
        elif currentLocation == "v":
            v_distances = {
                "r": 1,
                "o": 2,
                "y": 3,
                "g": 4,
                "b": 5,
                "v": 6,
            }
            distance += v_distances[char]
        currentLocation = char
    return distance

# Answer to part 1
print(f"The total distance is {total_distance(program)}!")

# Answer to part 2
order = "rvbgyo"
sorted = sorted(program, key= lambda c: order.index(c))

print(f"The maximum distance is {total_distance(sorted)}!")