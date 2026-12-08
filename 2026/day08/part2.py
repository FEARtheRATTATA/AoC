from math import isqrt

with open("input.txt") as infile:
    lines = infile.read().splitlines()

inp = [line.rsplit(" ", 1)[-1] for line in lines]

seed = inp[0]
start = int(inp[1]) + 100_000_000_000_000
length = int(inp[2])

s = {n+1:c for n, c in enumerate(seed)}
print(s)

def triang(n):
    return n*(n+1)//2

def itriang(n):
    return (isqrt(8 * n + 1) - 1) // 2

def expand(n):
    start = len(seed) + triang(n-1) + 1
    for k in range(n, 2*n):
        if not k in s:
            expand(itriang(k-len(seed)))
            if k not in s.keys():
                expand(itriang(k-len(seed))+1)

    part = [s[i] for i in range(n, 2*n)][::-1]
    
    for i in range(len(part)):
        s[start+i] = part[i]

    #print(n, s)

for i in range(start, start+length):
    if i not in s.keys():
        expand(itriang(i-len(seed)))
        if i not in s.keys():
            expand(itriang(i-len(seed))+1)

print("".join([s[i] for i in range(start, start+length)]))