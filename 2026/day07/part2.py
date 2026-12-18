import re

with open("input.txt") as infile:
    lines = infile.read().splitlines()

def reduce(A):
    p = 0
    for k in range(len(A[0])):
        for i in range(p, len(A)):
            if A[i][k] == 0:
                continue

            if i != p:
                A[i], A[p] = A[p], A[i]

            A[p] = [n/A[p][k] for n in A[p]]

            for q in range(len(A)):
                if q == p:
                    continue

                A[q] = [n - A[q][k]*m for n, m in zip(A[q], A[p])]

            p += 1
            if p >= len(A[0]):
                return A
    return A

A = [
    [1j, -2, -1j],
    [1, 1+1j, 1],
]

at = []
from_ = []
between = []
for line in lines:
    if "is at" in line:
        line = line.split(" is at " )
        n = line[1].split(",")
        at.append([line[0], int(n[0]) + int(n[1]) * 1j])

    if "from" in line:
        line = line.split(" is ")
        com = [line[0]]
        line = line[1].split(" from ")
        com.append(line[1])
        n = line[0].split(",")
        com.append(int(n[0]) + int(n[1]) * 1j)
        from_.append(com)

    if "between" in line:
        line = line.split(" is between ")
        com = [line[0]]
        line = line[1].split(" and ")
        com += line
        between.append(com)


variables = sorted({a[0] for a in at} | {*a[:-1] for a in from_} | {*a for a in between}, reverse=True)

A = []
for line in at:
    eq = [0 for _ in range(len(variables))]
    eq[variables.index(line[0])] = 1
    eq.append(line[1])
    A.append(eq)

for line in from_:
    eq = [0 for _ in range(len(variables))]
    eq[variables.index(line[0])] = 1
    eq[variables.index(line[1])] = -1
    eq.append(line[2])
    A.append(eq)

for line in between:
    eq = [0 for _ in range(len(variables))]
    eq[variables.index(line[0])] = -2
    eq[variables.index(line[1])] = 1
    eq[variables.index(line[2])] = 1
    eq.append(0)
    A.append(eq)

X = reduce(A)[0][-1]
print(f"{int(X.real)},{int(X.imag)}")
