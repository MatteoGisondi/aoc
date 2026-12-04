from pathlib import Path

TREE = "#"

with open(Path(__file__).parent / ".in", "r") as f:
    forest = [list(l.strip()) for l in f]


def istree(space):
    return space == TREE


def issquare(i, j, size):
    square = all(
        map(
            istree,
            (
                forest[i][j + size],  # top right
                forest[i + size][j],  # bottom left
                forest[i + size][j + size],  # bottom right
            ),
        )
    )
    return square


def a():
    w = h = len(forest)
    r = 0
    for i, row in enumerate(forest):
        for j, space in enumerate(row):
            if i == w - 1 or j == h - 1:
                continue
            if istree(space):
                for size in range(1, min(w - i, h - j)):
                    square = issquare(i, j, size)
                    r += square
    return r


if __name__ == "__main__":
    print(a())
