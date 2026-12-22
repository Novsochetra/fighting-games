"""The second raft of the Old Moat's ferry, drawn by hand on the world's pixels: two long logs lashed
under a deck of poles laid across, whose cut ends show, a post at either end with the block the rope
runs through, and what the hull does to the still water round it.

Called by sp_rides.py (`boats`); the rows match `spRaft` in src/data/boats.js: deck from column 15,
walk row 19, the waterline 12 rows under it.
"""
import numpy as np
from scipy import ndimage

from sp_zone_raft_load import ROPE, coil, great_coil, jar, put

WALK, WATER = 19, 31
# the rope runs this many rows over a deck (sp_zone_raft_rope.py)
ROPE_RISE = 16
WIDTH, HEIGHT = 136, 40

# warm timber lit from the upper left, its shade teal, its darkest a deep blue
WOOD = [(254, 231, 152), (232, 186, 108), (190, 140, 84), (150, 104, 64), (108, 74, 54), (70, 52, 46)]
SHADE = [(63, 102, 110), (40, 76, 96), (21, 40, 62), (9, 14, 32)]
FOAM = [(246, 252, 236), (200, 230, 220), (150, 200, 196)]
WET = [(24, 58, 72), (18, 46, 62), (30, 74, 84)]
# a log's rows from its lit top to its belly in the water
LOG_ROWS = [WOOD[1], WOOD[2], WOOD[2], WOOD[3], WOOD[3], SHADE[0], SHADE[1]]
# a pole's cut end, column by column: pale rim to the upper left, a dark heart, teal to the lower right
POLE_END = [[WOOD[2], WOOD[1], WOOD[2], SHADE[0]], [WOOD[0], WOOD[3], WOOD[4], SHADE[1]],
            [WOOD[1], WOOD[4], WOOD[5], SHADE[1]], [SHADE[0], SHADE[1], SHADE[1], SHADE[2]]]


def log(out, top, span, seed):
    left, right = span
    rng = np.random.default_rng(seed)
    for row, tone in enumerate(LOG_ROWS):
        inset = 1 if row in (0, len(LOG_ROWS) - 1) else 0
        for x in range(left + inset, right - inset):
            knot = 1 <= row <= 4 and rng.random() < 0.12
            put(out, x, top + row, WOOD[4] if knot else tone)

    for x, rings in ((left, [WOOD[1], WOOD[0], WOOD[3], WOOD[0], WOOD[2], SHADE[0]]),
                     (right - 1, [WOOD[2], WOOD[1], WOOD[4], WOOD[1], WOOD[3], SHADE[1]])):
        for row, tone in enumerate(rings):
            put(out, x, top + row, tone)


def poles(out, left, right, seed):
    rng = np.random.default_rng(seed)
    x = left
    while x < right:
        for dx, column in enumerate(POLE_END):
            for dy, tone in enumerate(column):
                put(out, x + dx, WALK + 1 + dy, tone)

        for dx in range(4):
            put(out, x + dx, WALK, WOOD[0] if dx < 2 else WOOD[1])

        x += 4 + int(rng.integers(0, 2))


def lashing(out, x, top, bottom):
    for y in range(top, bottom):
        put(out, x, y, ROPE[0] if y % 2 else ROPE[1])
        put(out, x + 1, y, ROPE[1] if y % 2 else ROPE[2])


def post(out, x, top):
    # a squared post through the deck, the block the rope runs through, a cap over it
    for y in range(top, WATER):
        for dx, tone in enumerate((WOOD[0], WOOD[2], WOOD[3], SHADE[1])):
            put(out, x + dx, y, tone)

    block = WALK - ROPE_RISE
    for y in range(block - 3, block + 4):
        for dx in range(-1, 5):
            edge = dx in (-1, 4) or y in (block - 3, block + 3)
            put(out, x + dx, y, SHADE[2] if edge else (WOOD[3] if dx < 2 else WOOD[4]))

    for dx, dy in ((1, -1), (2, -1), (0, 0), (3, 0), (1, 1), (2, 1)):
        put(out, x + dx, block + dy, ROPE[0] if dy < 0 else ROPE[1])

    for dx in range(-1, 5):
        put(out, x + dx, top - 1, WOOD[1] if dx < 2 else SHADE[0])


def outlined(out):
    solid = out[..., 3] > 0
    rim = ndimage.binary_dilation(solid) & ~solid
    rim[WATER:] = False
    out[rim] = (*SHADE[3], 255)


def shadow(out, left, right, seed):
    # under the waterline: the hull seen dark through the water, then its shadow broken by ripples
    rng = np.random.default_rng(seed)
    for y in range(WATER, HEIGHT):
        depth = y - WATER
        x = left + depth
        while x < right - depth:
            length = int(rng.integers(3, 12))
            if depth < 2 or rng.random() < 0.85 - depth * 0.09:
                for dx in range(min(length, right - depth - x)):
                    put(out, x + dx, y, WET[0] if depth < 2 else WET[1 + (depth + x // 9) % 2])

            x += length + (depth > 1) * int(rng.integers(1, 4))


def foam(out, left, right, seed):
    # the water laps along the hull and past its end, level: the wave it pushes is the scene's own (raft-bow), only under way
    rng = np.random.default_rng(seed)
    x = left
    while x < right:
        # in uneven runs, a row up the log here and there: evenly dashed, it reads as a stitched seam
        long, up = int(rng.integers(3, 15)), int(rng.random() < 0.28)
        for column in range(x, min(right, x + long)):
            put(out, column, WATER - up, FOAM[1 if column in (x, x + long - 1) else 0])

        x += long + int(rng.integers(2, 8))

    for row, first, last, tone in ((WATER, 0, 3, 0), (WATER, 4, 6, 1), (WATER + 2, -3, 4, 2)):
        for dx in range(first, last + 1):
            put(out, right + dx, row, FOAM[tone])


def log_raft():
    out = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    shadow(out, 6, 130, seed=3)
    log(out, 23, (4, 131), seed=2)
    log(out, 24, (8, 127), seed=1)
    poles(out, 9, 124, seed=4)
    for x in range(21, 118, 21):
        lashing(out, x, WALK + 1, WATER - 1)

    post(out, 15, 0)
    post(out, 115, 0)
    coil(out, 23, WALK - 1)
    # its load lies at the far end, clear of the leap from the first raft
    great_coil(out, 90, WALK)
    jar(out, 105, WALK)
    outlined(out)
    foam(out, 7, 128, seed=5)

    return out
