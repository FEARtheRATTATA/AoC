with open("input.txt") as infile:
    lines = infile.read().splitlines()

total = 0

for line in lines:
    digit1 = max(line[:-1])
    digit2 = max(line[line.index(digit1) + 1:])

    total += int(digit1 + digit2)

print(total)
