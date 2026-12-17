import math

with open("input.txt") as infile:
    text = infile.read()

regions = text.split("\n\n")
regions = [r.splitlines() for r in regions]
print(regions)

areas = []
for region in regions:
    areas.append([])
    walls = []
    for i in range(len(region[0])):
        if all(row[i] == "#" for row in region):
            walls.append(i)

    for wall1, wall2 in zip(walls[:-1], walls[1:]):
        areas[-1].append([row[wall1:wall2+1] for row in region])
print(areas)

def bfs(area):
    for a in area:
        print(a)

    S = None
    for i in range(len(area)):
        for j in range(len(area[i])):
            if area[i][j] == "S":
                assert not S
                S = (i, j)

    queue = [[S]]
    n = 0
    visited = {S}
    while len(queue[n]) > 0:
        queue.append([])
        for S in queue[n]:
            print(n, S)
            if area[S[0]][S[1]] == "@":
                return n
            
            for move in {(0,1), (1,0), (0,-1), (-1,0)}:
                S1 = tuple(map(sum, zip(S, move)))
                if area[S1[0]][S1[1]] != "#" and S1 not in visited:
                    visited.add(S1)
                    queue[n+1].append(S1)
        n += 1


    return -1

moves = []
for region in areas:
    moves.append([])
    for a in region:
        moves[-1].append(bfs(a))

print(moves)
print(math.prod([sum(m) for m in moves]))
