with open("input.txt") as infile:
    lines = infile.read().splitlines()[::-1]

lst = [[2026, 2026]]

for n, line in enumerate(lines):
    parts = line.split(" = ")[1].split(" if ")
    if parts[0][0] == 'a':
        parts[0] = parts[0].replace("+", "-")

    out = [sorted([eval(parts[0]) for acc in r]) for r in lst]
    if len(parts) > 1:
        ins = parts[1].split()
        if ins[1] == ">":
            out = ([[max(r[0], int(ins[2])+1), r[1]] for r in out if r[1] > int(ins[2])]
                   + [[r[0], min(r[1], int(ins[2]))] for r in lst if r[0] <= int(ins[2])])
        else:
            out = ([[r[0], min(r[1], int(ins[2])-1)] for r in out if r[0] < int(ins[2])]
                   + [[max(r[0], int(ins[2])), r[1]] for r in lst if r[1] >= int(ins[2])])

        lst = sorted(out)

        out = []
        i = 0
        start, end = lst[i]
        i = 1

        while i < len(lst):
            if end >= lst[i][0] - 1:
                end = lst[i][1]
            else:
                out.append([start, end])
                start, end = lst[i]
            i += 1
        out.append([start, end])

    lst = out

print(sum([r[1] - r[0] + 1 for r in lst]))
