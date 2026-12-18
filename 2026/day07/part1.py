with open("input.txt") as infile:
    lines = infile.read().splitlines()

coords = {}

i = 0
while i < len(lines):
    if "is at" in lines[i]:
        com = lines.pop(i)
        com = com.split(" is at ")
        coords[com[0]] = [int(n) for n in com[1].split(",")]
        i = -1
    
    elif "from" in lines[i]:
        if lines[i].rsplit(" ", 1)[-1] in coords:
            com = lines.pop(i)
            com = com.split()
            change = com[2].split(",")
            val = coords[com[4]]
            val = [val[i] + int(change[i]) for i in range(2)]
            coords[com[0]] = val
            i = -1

    elif "between" in lines[i]:
        s = lines[i].split()
        if s[-1] in coords and s[-3] in coords:
            lines.pop(i)
            p1 = coords[s[-1]]
            p2 = coords[s[-3]]
            coords[s[0]] = [(p1[i] + p2[i])/2 for i in range(2)]
            i = -1

    i += 1

print(lines)
print(coords)
print(coords["SHOVEL"])
