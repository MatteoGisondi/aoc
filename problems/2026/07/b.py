from pathlib import Path

import altair as alt
import polars as pl
import sympy as sp

alt.renderers.enable("browser")

FIND = "X"

with open(Path(__file__).parent / ".in", "r") as f:
    raw_instructions = [l.strip() for l in f]
    instructions = {}
    symbols = {}
    equations = []

    def loc(name):
        if name not in symbols:
            symbols[name] = sp.symbols(f"{name}_x {name}_y")
        return sp.Matrix(symbols[name])

    for instruction in raw_instructions:
        match instruction.split():
            case [source, "is", "at", coords]:
                rhs = sp.Matrix(list(map(int, coords.split(","))))
            case [source, "is", coords, "from", target]:
                rhs = loc(target) + sp.Matrix(list(map(int, coords.split(","))))
            case [source, "is", "between", target_x, "and", target_y]:
                rhs = (loc(target_x) + loc(target_y)) / 2
        equations.extend(loc(source) - rhs)


def resolve():
    unknowns = [s for pair in symbols.values() for s in pair]
    (solution,) = sp.linsolve(equations, unknowns)
    values = dict(zip(unknowns, solution))
    return {
        name: (int(values[x]), int(values[y]))
        for name, (x, y) in symbols.items()
        if values[x].is_number and values[y].is_number
    }

def plot(points):
    data = {
            "item": [],
            "x": [],
            "y": [],
        }
    for item, coordinates in points.items():
        data["item"].append(item)
        x, y = coordinates
        data["x"].append(x)
        data["y"].append(y)
    pl.from_dict(data).plot.point(
        x="x",
        y="y",
    ).properties(width=500, title="Chart").configure_scale(zero=False).configure_axisX(
        tickMinStep=1
    ).show()


def b():
    resolved = resolve()
    coords = resolved[FIND]
    # plot(resolved)
    return ",".join(map(str, coords))


if __name__ == "__main__":
    print(b())
