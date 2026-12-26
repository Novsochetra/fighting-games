"""The weaver ants' roads: painted ants going one way over a root, every other one under a leaf."""
from sp_painted import animal

# how far apart they go, a step of it to a beat
APART = 11


def ants_on(root, tops, beat):
    """`root` with four of them on it, on the beat's own places; `tops` its first row at every column."""
    out = root.copy()
    laden = animal('sp-life-small', 10, width=5, cover=0.4)
    bare = animal('sp-life-small', 10, box=(0, 11, 24, 24), width=4, cover=0.4)
    for i in range(4):
        walker = bare if i % 2 else laden
        x = 2 + (i * APART + beat * APART // 4) % (out.width - 10)
        out.paste(walker, (x, max(0, tops[x + 3] + 1 - walker.height)), walker)

    return out
