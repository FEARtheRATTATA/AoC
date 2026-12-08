with open("input.txt") as infile:
    lines = infile.read().splitlines()

inp = [line.rsplit(" ", 1)[-1] for line in lines]

seed = inp[0]
start = int(inp[1])
length = int(inp[2])

n = 1
string = seed

while len(string) < start + length:
    string += string[n-1:2*n-1][::-1]
    n += 1

print(string[start-1:start+length-1])