with open("input.txt") as infile:
    buttons = infile.read().split()

print(buttons)

def oct(n):
    if n == 0:
        return 0

    out = ""
    while n > 0:
        k = n // 8
        out += str(n - k*8)
        n = k

    return int(out[::-1])

def resolve(button):
    if button[1] == "b":
        return lambda n: (
            int(str(n)[:-1])
            if n >= 10
            else 0
        )

    if button[1] == "o":
        return oct

    if button[1] == "*":
        return lambda n: n * int(button[2])

    if button[1] == "/":
        return lambda n: n // int(button[2])

    if button[2] == "-":
        return lambda n:(
            int(str(n).replace(button[1], button[4]))
        )

    return lambda n: (
        int(str(n) + button[1])
    )

buttons = [resolve(b) for b in buttons]

reachable = [0]
queue = [0]

while len(queue) > 0:
    n = queue.pop()
    for b in buttons:
        k = b(n)
        if k >= 10000 or k in reachable:
            continue

        reachable.append(k)
        queue.append(k)

print(sum(reachable))
