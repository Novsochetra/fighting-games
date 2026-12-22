"""What grows on the broken corner and the step of the embankment the ferry leaves, right beside the landing's torch and
against the bright sky, so its outline is what is seen: a bush of uneven humps with stalks over them, creepers let down
the wall's face from under it, a fig's roots down the corner. Called by sp_zone_raft.py.
"""
import numpy as np

from sp_layers_west_kit import image, rgba
from sp_zone_raft_leaves import clump, put, settled

# the wall's own depth: blue-teal shade to full sun
LEAF = [(34, 54, 62), (50, 70, 62), (78, 88, 60), (108, 112, 66), (140, 138, 78), (176, 166, 94), (210, 196, 126)]
# a root as brown as the wall it holds: pale, it stood over the torch like a bolt of lightning
ROOT = [(40, 58, 66), (78, 76, 66), (112, 102, 78), (142, 128, 94)]
# the step's upper row, and its bush from the wall to the drop, clump by clump, the furthest first:
# (middle x and y, half width, half height, tone)
STEP = 138
CLUMPS = [
    (103, 137, 7, 3, 0.9), (115, 137, 8, 3, 0.6),
    (112, 127, 8, 6, 1.7), (101, 131, 6, 4, 1.9), (119, 132, 6, 4, 1.5),
    (106, 124, 6, 5, 3.4), (115, 130, 6, 4, 2.7), (99, 133, 5, 4, 3.3), (108, 133, 8, 4, 2.6), (122, 135, 4, 2, 2.4),
    # where the wall breaks off
    (149, 137, 6, 3, 2.1), (145, 136, 4, 2, 3.2),
]
# stalks over it: (foot, how far it bends, how tall)
STALKS = [(103, -4, 21), (107, 3, 26), (112, 6, 20), (118, 5, 13)]
# creepers from under it down the wall: (column, row it starts on, how long)
STRANDS = [(98, 139, 19), (103, 140, 9), (113, 140, 6), (121, 139, 12), (142, 140, 13), (146, 141, 27), (151, 140, 19), (154, 141, 8)]
# roots down the broken corner, each thinner toward its end: (the points it runs through, how thick)
ROOTS = [([(72, 105), (76, 111), (75, 118), (79, 126), (78, 134), (83, 143)], 4), ([(75, 117), (70, 124), (71, 131), (66, 137)], 3)]


def ink(step):
    return LEAF[max(0, min(len(LEAF) - 1, step))]


def stalk(out, foot, bend, tall, base):
    # a thin stem with small leaves in turn on either side, its tip in the sun
    for i in range(tall):
        x = foot + round(bend * (i / tall) ** 1.6)
        put(out, x, base - i, ink(2 + (i > tall * 0.6)))
        if i > tall * 0.45 and i % 3 == 0:
            side = 1 if i % 2 else -1
            put(out, x + side, base - i, ink(4 if side < 0 else 3))
            put(out, x + side * 2, base - i - 1, ink(5 if side < 0 else 4))

    put(out, foot + bend, base - tall, ink(5))


def strand(out, x, top, long):
    for i in range(long):
        column = x + round(0.9 * np.sin(i / 3.5 + x))
        put(out, column, top + i, ink(1 + i % 2))
        if i % 3 == 1:
            side = 1 if (i // 3 + x) % 2 else -1
            put(out, column + side, top + i, ink(5 if side < 0 else 3))
            put(out, column + side * 2, top + i + 1, ink(4 if side < 0 else 2))
            put(out, column + side, top + i + 1, ink(1))


def root(out, points, thick, lead):
    # pale on its left, its shade on the stone at its right, nothing of it past the stone's own edge
    top, foot = points[0][1], points[-1][1]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        for y in range(y0, y1 + (y1 == foot)):
            x = lead + round(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
            wide = max(1, round(thick * (1 - 0.8 * (y - top) / (foot - top))))
            for dx in range(wide + 1):
                tone = 0 if dx == wide else 1 if dx and dx == wide - 1 else 2 if y % 6 == 0 else 3
                if out[y, x + dx, 3]:
                    put(out, x + dx, y, ROOT[tone])


def grown_over(picture, lead):
    out = rgba(picture)
    for points, thick in ROOTS:
        root(out, points, thick, lead)

    for x, top, long in STRANDS:
        strand(out, x + lead, top, long)

    for foot, bend, tall in STALKS:
        stalk(out, foot + lead, bend, tall, STEP)

    leaves, rng = np.zeros_like(out), np.random.default_rng(12)
    for x, *rest in CLUMPS:
        clump(leaves, (x + lead, *rest), LEAF, rng)

    leaves = settled(leaves)
    # its foot is on the stone, but for a leaf or two over the lip
    leaves[STEP + 3:] = 0
    seen = leaves[..., 3] > 0
    out[seen] = leaves[seen]

    return image(out)
