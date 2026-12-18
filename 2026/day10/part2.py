import math

with open("input.txt") as infile:
    text = infile.read()

regions = text.split("\n\n")
regions = [r.splitlines() for r in regions]

areas = []
for region in regions:
    areas.append([])
    walls = []
    for i in range(len(region[0])):
        if all(row[i] == "#" for row in region):
            walls.append(i)

    for wall1, wall2 in zip(walls[:-1], walls[1:]):
        areas[-1].append([row[wall1:wall2+1] for row in region])

def bfs(area):
    for a in area:
        print(a)

    Ss = []
    for i in range(len(area)):
        for j in range(len(area[i])):
            if area[i][j] == "@":
                Ss.append((i, j))

    print(Ss)
    queue = [[Ss]]
    n = 0
    visited = {tuple(Ss)}
    while len(queue[n]) > 0:
        queue.append([])
        for Ss in queue[n]:
            print(n, Ss)
            if all((area[S[0]][S[1]] == "S" for S in Ss)):
                return n
            
            for move in {(0,1), (1,0), (0,-1), (-1,0)}:
                S1 = []
                for S in Ss:
                    if area[S[0] + move[0]][S[1] + move[1]] != "#":
                        S1.append(tuple(map(sum, zip(S, move))))
                    else:
                        S1.append(S)
                S1 = tuple(S1)

                if S1 not in visited:
                    visited.add(S1)
                    queue[n+1].append(S1)
        n += 1


    return -1


def astar(area):
    for a in area:
        for row in a:
            print(row)

    Ss = []
    shelters = []
    for a in area:
        for i in range(len(a)):
            for j in range(len(a[i])):
                if a[i][j] == "@":
                    Ss.append(i + j*1j)
                if a[i][j] == "S":
                    shelters.append(i + j*1j)

    print(Ss)
    print(shelters)

    d = {}
    def flood(sh):
        queue = [[sh]]
        N = 0
        while len(queue[N]) > 0:
            it = queue[N].pop()
            d[it] = N





    for sh in shelters:
        flood(sh)

    print(d)

    def dist(S, sh):
        return abs(sh.real - S.real) + abs(sh.imag - S.imag)

    for S, sh in zip(Ss, shelters):
        print(dist(S, sh))

    prio_queue = [[(S, 0, dist(S, sh)) for S, sh in zip(Ss, shelters)]]
    print(prio_queue)

    def minkey(elem):
        return sum(e[1] + e[2] for e in elem)

    def terrain(pos, a):
        return a[int(pos.real)][int(pos.imag)]
    
    prio_queue.sort(key=minkey)
    visited = {tuple(e[0] for e in prio_queue[0])}

    while len(prio_queue) > 0:
        prio_queue.sort(key=minkey)
        elem = prio_queue.pop(0)
        print(elem)
        if all(e[2] == 0 for e in elem):
            return elem
        for d in (1, -1, 1j, -1j):
            nmove = []
            for e, a, sh in zip(elem, area, shelters):
                if terrain(e[0] + d, a) != "#":
                    pos = e[0] + d
                else:
                    pos = e[0]

                g = e[1] + 1
                h = dist(pos, sh)

                nmove.append((pos, g, h))

            if tuple(m[0] for m in nmove) not in visited:
                visited.add(tuple(m[0] for m in nmove))
                prio_queue.append(nmove)
    return -1

for area in areas:
    print(astar(area))
