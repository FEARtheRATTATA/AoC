import math

with open("input.txt") as infile:
    lines = infile.read().splitlines()

lines = [line.split("-") for line in lines]
candidates = set()
for line in lines:
    candidates.add(int(line[0]))
    for j in line[1].split(","):
        candidates.add(int(j))

candidates = sorted(candidates)
n = len(candidates)

incidence = [[0 for _ in range(n)] for _ in range(n)]

compress = {
    v: i for i, v in enumerate(candidates)
}
uncompress = {v: i for i, v in compress.items()}

for v, es in lines:
    v = compress[int(v)]

    for e in es.split(","):
        e = compress[int(e)]
        incidence[v][e] = 1
        incidence[e][v] = 1

topright = min([k for k in range(n) if sum(incidence[k]) == 2])

s = int(math.sqrt(n))

grid = [[-1 for _ in range(s)] for _ in range(s)]

grid[0][0] = topright
visited = {topright}

for i in range(s):
    for j in range(s):
        if i == 0:
            if j == 0:
                continue
            prev = grid[i][j-1]
            candidates = [v for v, i in enumerate(incidence[prev]) if i == 1]

            candidates = [c for c in candidates
                          if sum(incidence[c]) <= 3
                          and c not in visited]
            v = min(candidates)
            grid[i][j] = v
            visited.add(v)

        elif j == 0:
            prev = grid[i-1][j]
            candidates = [v for v, i in enumerate(incidence[prev]) if i == 1]

            candidates = [c for c in candidates
                          if sum(incidence[c]) <= 3
                          and c not in visited]
            v = min(candidates)
            grid[i][j] = v
            visited.add(v)

        else:
            p1 = grid[i-1][j]
            p2 = grid[i][j-1]

            c1 = {v for v, i in enumerate(incidence[p1]) if i == 1}
            c2 = {v for v, i in enumerate(incidence[p2]) if i == 1}

            candidates = c1 & c2

            candidates = candidates - visited

            v = min(candidates)
            grid[i][j] = v
            visited.add(v)



def translate(x, y):
    return (s-y + 19, s-x + 25)

for i in range(s):
    for j in range(s):
        if uncompress[grid[i][j]] in [1,2,3,2026]:
            print(f"orig {uncompress[grid[i][j]]}: ({i}, {j})")
            print(f"trans: {uncompress[grid[i][j]]}: {translate(i, j)}")

