from collections import deque
from pathlib import Path

with open(Path(__file__).parent / ".in", "r") as f:
    buttons = [l.strip() for l in f.readline().split()]


def apply(button, r):
    button = button.replace("[", "")
    button = button.replace("]", "")
    match list(button):
        case [a]:
            return int(a) if r == 0 else int(str(r) + a)
        case ["*", a]:
            return r * int(a)
        case ["/", a]:
            return r // int(a)
        case [a, "-", ">", b]:
            return int(str(r).replace(a, b))
        case ["o", "c", "t"]:
            return int(oct(r)[2:])
        case ["b", "k", "s", "p"]:
            return 0 if len(str(r)) == 1 else int(str(r)[:-1])


def limit_apply(r, button, limit=4):
    result = apply(button, r)
    return result if len(str(result)) <= limit else r


def calc(v, button):
    return limit_apply(v, button)


def b():
    result = {0: ""}
    queue = deque([0])
    while queue:
        v = queue.pop()
        for button in buttons:
            c = calc(v, button)
            if result.get(c) is None:
                result[c] = button
                queue.append(c)
    return sum(result.keys())


if __name__ == "__main__":
    print(b())
