from math import isqrt
from pathlib import Path

seed = ""
password_start = -1
password_length = -1

with open(Path(__file__).parent / ".in", "r") as f:
    for l in f:
        k, v = l.strip().split(": ")
        locals().update({k.lower().replace(" ", "_"): v if v.isalpha() else int(v)})
    password_start += 100000000000000


def previous(i):
    j = i - len(seed)
    m = (isqrt(8 * j + 1) - 1) // 2
    k = j - m * (m + 1) // 2
    return 2 * m - k


def get(i):
    if i < len(seed):
        return seed[i]
    return get(previous(i))


def a():
    password = ""
    for i in range(password_length):
        password += get(password_start - 1 + i)
    return password


if __name__ == "__main__":
    print(a())
