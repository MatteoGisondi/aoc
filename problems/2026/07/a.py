from pathlib import Path

FIND = "SHOVEL"

with open(Path(__file__).parent / ".in", "r") as f:
    raw_instructions = [l.strip() for l in f]
    instructions = {}
    for instruction in raw_instructions:
        match instruction.split():
            case [source, "is", "at", coords]:
                instructions[source] = {
                    "is": tuple(map(int, coords.split(","))),
                    "type": "precise",
                }
            case [source, "is", coords, "from", target]:
                instructions[source] = {
                    "delta": tuple(map(int, coords.split(","))),
                    "target": target,
                    "type": "relative",
                }
            case [source, "is", "between", target_x, "and", target_y]:
                instructions[source] = {
                    "target_x": target_x,
                    "target_y": target_y,
                    "type": "between",
                }


def relative(target, delta):
    return tuple(map(sum, zip(target, delta)))


def _between(pair):
    return (pair[0] + pair[1]) // 2


def between(a, b):
    return tuple(map(_between, zip(a, b)))


def resolve(item):
    instruction = instructions[item]
    match instruction["type"]:
        case "precise":
            return instruction["is"]
        case "relative":
            return relative(resolve(instruction["target"]), instruction["delta"])
        case "between":
            return between(
                resolve(instruction["target_x"]), resolve(instruction["target_y"])
            )


def a():
    coords = resolve(FIND)
    return ','.join(map(str, coords))


if __name__ == "__main__":
    print(a())
