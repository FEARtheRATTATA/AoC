import math
import time

with open("input.txt") as infile:
    text = infile.read()

regions = text.split("\n\n")
regions = [r.splitlines() for r in regions]


def astar(region):
    bots = []
    shelters = []
    for i in range(len(region)):
        for j in range(len(region[i])):
            if region[i][j] == "@":
                bots.append(i + j*1j)
            if region[i][j] == "S":
                shelters.append(i + j*1j)

    d = {}
    def flood(sh):
        queue = [[sh]]
        N = 0
        while len(queue[N]) > 0:
            queue.append([])
            for it in queue[N]:
                d[it] = N
                for move in {1, -1, 1j, -1j}:
                    it2 = it + move
                    if (
                        region[int(it2.real)][int(it2.imag)] != "#" 
                        and it2 not in d.keys()
                    ):
                        queue[N+1].append(it2)
            N += 1

    for sh in shelters:
        flood(sh)

    # prio_queue = [[0] + [r for r in bots]]
    prio_queue = [[]]

    def minkey(elem):
        return max(d[e] + elem[0] for e in elem[1:])

    def terrain(pos):
        return region[int(pos.real)][int(pos.imag)]

    elem = [0] + [r for r in bots]
    k = minkey(elem)
    while len(prio_queue) <= k:
        prio_queue.append([])
    prio_queue[k].append(elem)

    visited = {tuple(e for e in prio_queue[0][1:])}

    N = 0
    while N < len(prio_queue):
        while len(prio_queue[N]) == 0:
            N += 1
        elem = prio_queue[N].pop()
        if tuple(elem[1:]) in visited:
            continue
        visited.add(tuple(elem[1:]))

        for move in (1, -1, 1j, -1j):
            nmove = [elem[0] + 1]
            for e in elem[1:]:
                if terrain(e + move) != "#":
                    pos = e + move
                else:
                    pos = e

                nmove.append(pos)

            if all(terrain(pos) == "S" for pos in nmove[1:]):
                return nmove
            k = minkey(nmove)
            while len(prio_queue) <= k:
                prio_queue.append([])
            prio_queue[k].append(nmove)
    return -1

start = time.time()
ans = []
for region in regions:
    ans.append(astar(region)[0])
print(ans)
print(math.prod(ans))
print("time taken: ", time.time() - start)