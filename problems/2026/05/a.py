from itertools import product
from pathlib import Path

MAX_BUTTON_PRESSES = 3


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


def calc(instructions):
    r = 0
    for instruction in instructions:
        r = apply(instruction, r)
    return r, instructions


def a():
    return sum(dict(map(calc, product(buttons, repeat=MAX_BUTTON_PRESSES))).keys())


if __name__ == "__main__":
    print(a())
