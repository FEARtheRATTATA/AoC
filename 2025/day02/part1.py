def silly_id(n):
    return (
        len(n) % 2 == 0
        and n[:len(n)//2] == n[len(n)//2:]
    )

with open("input.txt") as infile:
    ranges = [x.split("-") for x in infile.read().split(",")]

lst = []

for (start, end) in ranges:
    for i in range(int(start), int(end) + 1):
        if silly_id(str(i)):
            lst.append(i)

print(sum(lst))
