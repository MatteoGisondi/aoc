from pathlib import Path

path = Path(__file__)

colors = 'roygbv'

with open(path.parent / ".in", "r") as f:
    program = f.readline().strip()

result = 0
i = 0
for c in program:
    l = abs((colors.index(c) - colors.index(colors[i])) % len(colors))
    d = l if l else len(colors)
    i = (i + d) % len(colors)
    result += d

print(result)
