with open("input.txt") as infile:
    lines = infile.read().splitlines()

cnt = 0

for x in range(len(lines)):
    for y in range(len(lines[x])):
        N = 1
        while x + N < len(lines) and y + N < len(lines[x]):
            if (lines[x][y] == "#" and lines[x][y+N] == "#" and lines[x+N][y] == "#" and lines[x+N][y+N] == "#"):
                cnt += 1
            N += 1

print(cnt)