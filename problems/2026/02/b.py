from pathlib import Path

path = Path(__file__)

colors = "roygbv"

def distance(c1, c2):
    return abs((colors.index(c2) - colors.index(c1)) % len(colors))

def sort_key(c):
    i = colors.index(c)
    return (i, c) if i else (len(colors), c)

with open(path.parent / ".in", "r") as f:
    program = f.readline().strip()

program = sorted(program, key=sort_key, reverse=True)

result = 0
i = 0
for c in program:
    l = distance(colors[i], c)
    d = l if l else len(colors)
    i = (i + d) % len(colors)
    result += d

print(result)
