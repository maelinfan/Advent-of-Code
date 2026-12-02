'''
Brainstorming:

Dictionary? --> Loop through the list, create a key for each entry, 
                let values be the amount of times it shows up.
                If the entry is already in the dictionary, value += 1

Then find the three most common entries and multiply them together.
'''

with open("day1_input.txt") as input:
    lines = input.read().split()

entries = {}

for line in lines:
    if line not in entries:
        entries[line] = 1
    else:
        entries[line] += 1

counts = list(entries.items())
counts.sort(key=lambda entry: entry[1], reverse=True)

# Answer to part 1
answer1 = 1
for item in counts[:3]:
    answer1 = answer1 * (int(item[0]))

print(f"Part 1's answer is {answer1}!")

# Answer to part 2
answer2 = 1
for item in counts[-3:]:
    answer2 = answer2 * (int(item[0]))

print(f"Part 2's answer is {answer2}!")

