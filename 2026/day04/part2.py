with open("input.txt") as infile:
    line = infile.read().replace("\n", "")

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
        print(n)
        break

    n += 1