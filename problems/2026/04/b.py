from itertools import permutations
from pathlib import Path

COLORS = "roygbv"
ILLEGIBLE_COLOR = "?"

with open(Path(__file__).parent / ".in", "r") as f:
    barcodes = [''.join([l.strip() for l in f])]


def discard_illegible(s, illegible=ILLEGIBLE_COLOR):
    colors = s.copy()
    colors.discard(illegible)
    return colors


def equivalent(chunk1, chunk2):
    for c1, c2 in zip(chunk1, chunk2):
        if c1 == ILLEGIBLE_COLOR or c2 == ILLEGIBLE_COLOR:
            continue
        if c1 != c2:
            return False
    return True


def min_instructions(barcode):
    barcode = barcode.rstrip(ILLEGIBLE_COLOR)
    if max(1, len(discard_illegible(set(barcode)))) == 1:
        return 1
    for size in range(2, len(barcode)):
        chunks = [barcode[i : i + size] for i in range(0, len(barcode), size)]
        chunks[-1] = chunks[-1].ljust(size, ILLEGIBLE_COLOR)
        if all(equivalent(*permutation) for permutation in permutations(chunks, 2)):
            return size
    return len(barcode)


def b():
    return sum(map(min_instructions, barcodes))


if __name__ == "__main__":
    print(b())
