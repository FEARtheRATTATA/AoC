with open("input.txt") as infile:
    program = infile.read().splitlines()

acc = 2026
for line in program:
    if "if" in line:
        line += " else acc"
    exec(line)
print(acc)