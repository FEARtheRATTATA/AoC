with open("input.txt") as infile:
    lines = infile.read().splitlines()

cnt = 0

for x in range(len(lines)):
    for y in range(len(lines[x])):
        if lines[x][y] == "#":
            a = 0
            while x - a >= 0 and y + a < len(lines[x]):
                b = 1
                while x + b < len(lines) and y + a + b < len(lines[x]):
                    if (lines[x][y] == "#" and lines[x-a][y+b] == "#" and lines[x+b][y+a] == "#" and lines[x+b-a][y+a+b] == "#"):
                        cnt += 1
                    b += 1
                a += 1

print(cnt)