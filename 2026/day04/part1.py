with open("input.txt") as infile:
    lines = infile.read().splitlines()

s = 0

for line in lines:
    n = 1
    while True:
        flag = True
        for i in range(n):
            l = None
            for k in range(i, len(line), n):
                if line[k] == "?":
                    continue

                if l:
                    if line[k] != l:
                        flag = False
                        break

                else:
                    l = line[k]

        if flag:
            s += n
            break

        n += 1

print(s)