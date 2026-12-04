from pathlib import Path

TREE = "#"

with open(Path(__file__).parent / ".in", "r") as f:
    forest = [list(l.strip()) for l in f]


def istree(space):
    return space == TREE


def issquare(i, j, a, b):
    square = all(
        map(
            istree,
            (
                forest[i + a + b][j + a - b],
                forest[i + a][j - b],
            ),
        )
    )
    return square


def b():
    w = h = len(forest)
    r = 0
    for i, row in enumerate(forest):
        for j, space in enumerate(row):
            if i == w - 1 or j == h - 1:
                continue
            if istree(space):
                for a in range(1, min(w - j, h - i)):
                    for b in range(min(h - i - a, j + 1)):
                        if not istree(forest[i + b][j + a]):
                            continue
                        if issquare(i, j, a, b):
                            r += 1
    return r


if __name__ == "__main__":
    print(b())
