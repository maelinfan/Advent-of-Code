"""
Brainstorming:

- Is there some equation that will tell me what range I need to loop through
to get a password long enough to encompass where the start is?
    - my string should be at least len(password start) + len(pasword)
    - instead i can use a while loop and loop while password length <= the length
    it's supposed to be

- loop through a range, keeping track of start index and length
    - with each loop, the value at start index gets appended to end, in reverse, and 
    start index and length is increased by one
- then go to string[password start] and pull out the password
"""
from math import isqrt

# Answer to part 1
with open("2026/day8_input.txt") as f:
    info = {}
    for line in f.read().splitlines():
        item, val = line.split(": ")
        info[item] = val

password = info["Seed"]
password_start = int(info["Password start"])
password_length = int(info["Password length"])


def password_finder(password, password_start, password_length):
    n = 0
    length = 1
    while len(password) <= password_start + password_length:
        if n == 0:
            password += password[n]
            n += 1
            length += 1
        else:
            letters = password[n:n+length]
            password += "".join(reversed(letters))
            n += 1
            length += 1
    return password[password_start - 1:password_start + password_length - 1]

print(password_finder(password, password_start, password_length))

# Answer to part 2

password_start2 = password_start + 100000000000000

def find_letter(password, position):
    start_length = len(password)
    while position >= start_length:
        step = (1 + isqrt(1 + 8 * (position - start_length))) // 2
        offset = position - (start_length + step * (step - 1) // 2)
        position = 2 * step - 2 - offset
    return password[position]

answer = ""
for i in range(password_length):
    answer += find_letter(password, password_start2 - 1 + i)
print(answer) 