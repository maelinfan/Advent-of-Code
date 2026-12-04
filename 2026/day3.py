"""
Brainstorming:

Some sort of spiral loop? <-- will probably be very clunky/has a lot of things to keep track of...
Maybe some sort of matrix? Create a coordinate grid?
    - walk to the edge of the row
        - when you come across a tree, save that coordinate point
            - walk along x until you find another tree and record that as distance D
            - walk down D and see if you hit a tree
                - if so, walk backwards D and see if you hit a tree
                    - if so, that's a square
            - go back to original coordinate point and keep walking
"""

with open("2026/day3_input.txt") as input:
    text = input.read()

# Answer to part 1
def parse_trees(text):
    """Return a set of (row, col) for every tree (#)."""
    trees = set()
    lines = text.splitlines()

    for row, line in enumerate(lines):
        for col, ch in enumerate(line):
            if ch == "#":
                trees.add((row, col))
    return trees

def count_squares(trees, height, width):
    count = 0

    for (row, col) in trees:
        max_D = min(height - 1 - row, width - 1 - col)

        for d in range(1, max_D + 1):
            top_right = (row, col + d)
            bottom_left = (row + d, col)
            bottom_right = (row + d, col + d)

            if (top_right in trees) and (bottom_left in trees) and (bottom_right in trees):
                count += 1

    return count

def solve(text):
    lines = text.splitlines()
    trees = parse_trees(text)
    return count_squares(trees, len(lines), len(lines[0]))

print(solve(text))

# Answer to part 2
def parse_trees2(text):
    trees2 = set()
    for row, line in enumerate(text.splitlines()):
        for col, ch in enumerate(line):
            if ch == "#":
                trees2.add((row, col))
    return trees2


def count_squares2(trees2):
    count = 0

    for (r1, c1) in trees2:
        for (r2, c2) in trees2:
            if (r1, c1) == (r2, c2):
                continue

            dr, dc = r2 - r1, c2 - c1      # side from A to B
            wr, wc = -dc, dr               # same length, turned 90 degrees

            C = (r2 + wr, c2 + wc)         # B + w
            D = (r1 + wr, c1 + wc)         # A + w

            if C in trees2 and D in trees2:
                count += 1

    return count // 4                      # each square is found once per side


def solve2(text):
    return count_squares2(parse_trees(text))

print(solve2(text))