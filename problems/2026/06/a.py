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


def a():
    for light, targets in lights.copy().items():
        for target in targets:
            lights[target] = lights.setdefault(target, set())
            lights[target].add(light)
    grid = to_grid(lights.copy(), corner(lights))
    l = len(grid)
    return grid[l // 2][l // 2]


if __name__ == "__main__":
    print(a())
