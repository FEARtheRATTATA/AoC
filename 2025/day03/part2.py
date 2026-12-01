with open("input.txt") as infile:
    lines = infile.read().splitlines()

total = 0

for line in lines:
    prev_index = -1
    number = []

    for left in range(11, -1, -1):
        working_part = line[prev_index + 1 : -left] if left != 0 else line[prev_index + 1:]
        number.append(max(working_part))
        prev_index = line.index(number[-1], prev_index + 1)

    total += int("".join(number))

print(total)
