from pathlib import Path
from collections import Counter
from functools import reduce
from operator import mul

path = Path(__file__)

f_in = f"{path.parent}/.in"

with open(f_in, "r") as f:
    lines = list(int(i) for i in f.readlines())

common = [x for x, _ in Counter(lines).most_common()][-3:]
res = reduce(mul, common)

print(res)
