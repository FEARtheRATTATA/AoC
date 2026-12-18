import math

with open("input.txt") as infile:
    text = infile.read()

regions = text.split("\n\n")
regions = [r.splitlines() for r in regions]

print(regions)


def astar(region):
    for row in region:
        print(row)


    bots = []
    shelters = []
    for i in range(len(region)):
        for j in range(len(region[i])):
            if region[i][j] == "@":
                bots.append(i + j*1j)
            if region[i][j] == "S":
                shelters.append(i + j*1j)

    print(bots)
    print(shelters)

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


    prio_queue = [[0] + [r for r in bots]]

    def minkey(elem):
        return (max(d[e] + elem[0] for e in elem[1:]), elem[0])

    def terrain(pos):
        return region[int(pos.real)][int(pos.imag)]
    
    visited = {tuple(e for e in prio_queue[0][1:])}

    while len(prio_queue) > 0:
        prio_queue.sort(key=minkey)
        if len(prio_queue) < 20:
            print(prio_queue)
        elem = prio_queue.pop(0)
        if all(terrain(e) == "S" for e in elem[1:]):
            print(elem)
            return elem

        for move in (1, -1, 1j, -1j):
            nmove = [elem[0] + 1]
            for e in elem[1:]:
                if terrain(e + move) != "#":
                    pos = e + move
                else:
                    pos = e

                nmove.append(pos)

            if tuple(nmove[1:]) not in visited:
                visited.add(tuple(nmove[1:]))
                prio_queue.append(nmove)
    return -1

ans = []
for region in regions:
    ans.append(astar(region)[0])
print(ans)
print(math.prod(ans))
