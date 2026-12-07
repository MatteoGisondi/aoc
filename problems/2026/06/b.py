from math import sqrt
from pathlib import Path

with open(Path(__file__).parent / ".in", "r") as f:
    lights = {}
    for l in f:
        light, targets = l.split("-")
        lights[int(light)] = set(map(int, targets.strip().split(",")))


def is_corner(edges):
    return len(edges) == 2


def is_edge(edges):
    return len(edges) == 3


def corner(graph):
    for node, edges in graph.items():
        if is_corner(edges):
            return node


def next_edge(graph, node):
    return min(graph[node], key=lambda e: len(graph[e]))


def drop(graph, previous, node):
    below = graph[previous] - {node}
    for neighbour in graph[previous]:
        graph[neighbour].discard(previous)
    del graph[previous]
    return below.pop() if below else None


def to_grid(graph, start):
    size = int(sqrt(len(graph)))
    row, below = [], []
    node = start
    for i in range(size):
        row.append(node)
        previous = node
        node = next_edge(graph, node) if i < size - 1 else None
        below.append(drop(graph, previous, node))
    grid = [row]
    for _ in range(size - 1):
        row, below = below, []
        for i, previous in enumerate(row):
            node = row[i + 1] if i < size - 1 else None
            below.append(drop(graph, previous, node))
        grid.append(row)
    return grid


def flip(grid):
    return grid[::-1]


def b():
    for light, targets in lights.copy().items():
        for target in targets:
            lights[target] = lights.setdefault(target, set())
            lights[target].add(light)
    grid = to_grid(lights.copy(), corner(lights))

    grid = flip(grid)

    # [print(*[i if i in range(4) else "-" for i in row]) for row in grid]
    # print()

    w = len(grid[0])
    # coords = []
    h_offset, v_offset = 20, 26  # found manually...
    for i in range(w):
        # coords.append([])
        for j in range(w):
            # coords[w - i - 1].append((j + h_offset, i + v_offset))
            if grid[w - 1 - i][j] == 2026:
                return ",".join(map(str, (j + h_offset, i + v_offset)))
    # [print(*[','.join(map(str, coord)) if coord in [(47, 30), (29, 59), (56, 35)] else "-" for coord in row]) for row in coords]


if __name__ == "__main__":
    print(b())
