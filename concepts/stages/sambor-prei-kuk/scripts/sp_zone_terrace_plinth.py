"""The lions' plinths on the Lion Terrace (`dress/te-lion-plinth.png`, `-b.png`): pedestals 24 w high, the
lions' `pair.rise`, and 64 across, wide enough for every paw. A worn slab with a course of lotus petals under
it, a die of stones no two alike, a rolled base stepping out onto the flags. The sun is on its left end and its
top edges and gives way stone by stone to blue-teal at its lower right. Each is broken in places of its own.

Its last row is its own shade, on the row over the walk line, so the flags' lip runs on lit under it.
"""
import numpy as np

from sp_zone_terrace_plinth_wear import PAD, RISE, WIDTH, chipped, cracked, grown, outline, tone
from sp_zone_terrace_stone import Paint

# a lotus petal standing up, row by row: its lit side, its middle rib, its side in shade and its edge, and the tip of
# the next row's petal behind it; '.' the deep between them
PETAL = ['...r....', '..lrs...', '.llrss.b', 'lllrsseb', '.llrse.b']
TONES = {'l': 1, 'r': 0, 's': 3, 'e': 5, 'b': 4, '.': 6}
# how each is broken: chips out of its slab and its base (x, row, how wide, how deep), the die's stones, its cracks
# (path), moss (x, row, wide), the petals gone (from, to)
BROKEN = {
    'a': dict(
        chips=[(0, 0, 4, 3), (41, 0, 6, 2), (62, 0, 2, 2), (0, 21, 2, 2), (57, 21, 7, 2)], stones=(4, 17, 25, 41, 50, 60),
        cracks=[[(45, 1), (44, 5), (47, 9), (45, 13), (48, 17), (46, 22)], [(13, 10), (15, 13), (13, 16)]],
        moss=[(8, 17, 7), (50, 0, 6), (30, 17, 4)], gone=(29, 36), seed=31,
    ),
    'b': dict(
        chips=[(12, 0, 5, 2), (58, 0, 6, 4), (0, 21, 6, 2), (33, 21, 4, 2)], stones=(4, 12, 28, 36, 53, 60),
        cracks=[[(26, 1), (28, 5), (26, 10), (29, 14), (28, 17)], [(47, 10), (45, 13), (46, 16), (43, 20), (44, 23)]],
        moss=[(2, 0, 5), (40, 17, 8), (20, 17, 4)], gone=(50, 60), seed=47,
    ),
}


def moulding(paint, y, inset, step):
    """one row of a moulding, its left end catching the sun, its right end turned away"""
    for x in range(inset, WIDTH - inset):
        edge = -1 if x <= inset + 1 else 2 if x >= WIDTH - inset - 2 else 0
        paint.put(PAD + x, y, tone(step + edge, x, y))


def petals(paint, top, inset, gone):
    """a course of lotus petals under the slab, each coming to a point over its rib, some of them lost"""
    for x in range(inset, WIDTH - inset):
        lost = gone[0] <= x < gone[1]
        for row, line in enumerate(PETAL):
            step = (5 if row > 2 else 6) if lost else TONES[line[(x - inset) % len(line)]]
            paint.put(PAD + x, top + row, tone(step, x, top + row))


def die(paint, top, rows, stones, rng):
    """the pedestal's body: stones of every length, each a mass of its own under the petals' shade"""
    for start, end in zip(stones, stones[1:]):
        own = int(rng.integers(0, 2))
        for x in range(start, end):
            for row in range(rows):
                step = 2 + own + (row > rows * 0.6)
                if row == 0:
                    step = 5
                elif x == end - 1:
                    step = 7
                elif x == start or row == 1:
                    step = 1 + own

                paint.put(PAD + x, top + row, tone(step, x, top + row))

        for _ in range(max(1, (end - start) // 6)):
            x, row = int(rng.integers(start + 2, max(start + 3, end - 3))), int(rng.integers(2, rows - 1))
            paint.put(PAD + x, top + row, tone(5, x, top + row))
            paint.put(PAD + x + 1, top + row, tone(4, x, top + row))
            paint.put(PAD + x, top + row + 1, tone(0 + own, x, top + row))


# each row of the pedestal: (inset from either side, ramp step); the petals and the die are drawn apart
SLAB = [(0, 0), (0, 1), (0, 3), (1, 6)]
BASE = [(3, 6), (2, 0), (1, 1), (1, 3), (0, 0), (0, 2), (0, 7)]
PETALS_AT, DIE_AT, BASE_AT = 4, 10, 17


def plinth(which='a'):
    ways = BROKEN[which]
    rng = np.random.default_rng(ways['seed'])
    paint = Paint(WIDTH + 2 * PAD, RISE)
    for y, (inset, step) in enumerate(SLAB):
        moulding(paint, y, inset, step)

    petals(paint, PETALS_AT, 2, ways['gone'])
    moulding(paint, DIE_AT - 1, 3, 6)
    die(paint, DIE_AT, BASE_AT - DIE_AT, ways['stones'], rng)
    for i, (inset, step) in enumerate(BASE):
        moulding(paint, BASE_AT + i, inset, step)

    joints(paint, ways['stones'])
    chipped(paint, ways['chips'], rng)
    for path in ways['cracks']:
        cracked(paint, path)

    grown(paint, ways['moss'], rng)
    outline(paint)

    return paint.values


def joints(paint, stones):
    """the slab and the base are of more than one stone too, never parted over one another"""
    for x, rows in ((stones[2] + 7, range(0, 4)), (stones[1] + 4, range(18, 24)), (stones[3] + 6, range(18, 24))):
        for row in rows:
            paint.put(PAD + x, row, tone(6, x, row))
            paint.put(PAD + x + 1, row, tone(1, x, row))
