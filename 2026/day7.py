"""
Brainstorming:

Which approach is better?
    1. Map out all the connections, and then find shovel
    2. Start with shovel and map out connections as I go

What's the best way to represent a coordinate grid?
    - Do I need to make a graph?
        - Can I just do a dictionary with tuple values, use math to alter tuples

Looping through the input:
    - Regex matching? Or just splitlines?
        - lines either take the form A is +X,+Y from B OR A is between B and C OR A is at +X,+Y
    - Loop through input, take the directions and use that to create a new dictionary entry
    - I know what shovel is between, so stop when those keys have values
"""
# Answer to part 1
def parse(text):
    rules = {}
    for line in text.strip().splitlines():
        name, rule = line.split(" is ")
        rules[name] = rule.split()
    return rules

with open("2026/day7_input.txt") as text:
    rules = parse(text.read())

def locate(name, rules, coords):
    if name in coords:
        return coords[name]
    
    instruction = rules[name]
    if instruction[0] == "at":
        x, y = instruction[1].split(",")
        x = int(x)
        y = int(y)
        coords[name] = (x, y)
    elif instruction[0] == "between":
        ax, ay = locate(instruction[1], rules, coords)
        bx, by = locate(instruction[3], rules, coords)
        coords[name] = ((ax + bx) // 2, (ay + by) // 2)
    else:
        ax, ay = instruction[0].split(",")
        ax = int(ax)
        ay = int(ay)
        bx, by = locate(instruction[2], rules, coords)
        coords[name] = ((ax + bx), (ay + by))
    
    return coords[name]

print(locate("SHOVEL", rules, {}))

# Answer to part 2 (had to go to reddit)
from fractions import Fraction

with open("2026/day7_input.txt") as f:
    lines = [line.split() for line in f.read().strip().splitlines()]

names = {w for words in lines for w in words if w.isupper()}
order = sorted(names - {"X"}) + ["X"]   # X goes last
col = {n: i for i, n in enumerate(order)}

pivots = {}  # column -> (row, rhs)
for name, _, *ins in lines:
    row, rhs = {}, [Fraction(0), Fraction(0)]

    def add(var, c):
        row[col[var]] = row.get(col[var], 0) + Fraction(c)
        if row[col[var]] == 0:
            del row[col[var]]

    if ins[0] == "at":
        add(name, 1)
        rhs = [Fraction(v) for v in ins[1].split(",")]
    elif ins[0] == "between":
        add(name, 2)
        add(ins[1], -1)
        add(ins[3], -1)
    else:
        add(name, 1)
        add(ins[2], -1)
        rhs = [Fraction(v) for v in ins[0].split(",")]

    # forward elimination
    while row:
        p = min(row)
        if p not in pivots:
            pivots[p] = (row, rhs)
            break
        prow, prhs = pivots[p]
        factor = row[p] / prow[p]
        for c, v in prow.items():
            add(order[c], -factor * v)
        rhs = [r - factor * s for r, s in zip(rhs, prhs)]

last = col["X"]
if last in pivots:
    row, rhs = pivots[last]
    print("X:", [str(r / row[last]) for r in rhs])
else:
    print("X is not determined")