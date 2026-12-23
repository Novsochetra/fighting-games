"""The stack of baulks the raiders' stage leans on: logs squared with an adze and laid crosswise, no two as long or as
thick, dark gaps between the ends one can see the scaffold's far posts through, a slipped one wedged, a rope round
the lot. Honey-gold where the day reaches it, brown and green at its foot."""
import numpy as np

from bm_kit_matter import noise
from bm_props_bits import beam
from bm_props_matter import blank, put
from bm_props_parts import patched, roped
from bm_props_shapes import lined
from bm_props_wood import board

NEW = 'new_timber'
SIZE = (46, 74)
# long sides, as (left, row, length, how thick)
LONG = [(4, 8, 38, 8), (1, 26, 43, 7), (5, 43, 37, 9), (0, 62, 44, 8)]
# ends toward us, as (left, row, how wide, how tall)
ENDS = [(6, 15, 12, 12), (28, 16, 10, 11), (3, 32, 10, 12), (18, 33, 8, 11), (31, 32, 12, 12), (8, 51, 13, 12), (30, 52, 9, 11)]


def end_grain(wide, tall, seed, base):
    """The end of a squared log: rings round a heart that is never in the middle, a check run out from it."""
    random = np.random.default_rng(seed)
    y, x = np.mgrid[0:tall, 0:wide]
    heart = np.array([wide, tall]) * random.uniform(0.36, 0.62, 2)
    far = np.hypot(x - heart[0], (y - heart[1]) * 1.1)
    out = base + 0.1 * np.cos(far * 1.9 + random.uniform(0, 2)) - 0.012 * far
    out += noise((16, 16), (4, 4), seed)[:tall, :wide] * 0.08
    turn = random.uniform(0, 2 * np.pi)
    for step in range(1, int(max(wide, tall) * 0.6)):
        column, row = (heart + np.array([np.cos(turn), np.sin(turn)]) * step).round().astype(int)
        if 0 < row < tall - 1 and 0 < column < wide - 1:
            out[row, column] = 0.16

    out[int(heart[1]), int(heart[0])] = 0.1
    out[1, 1:-1] += 0.2
    out[1:-1, 1] += 0.1
    out[-2, 1:-1] -= 0.14

    return lined(np.clip(out, 0.13, 0.96), random.integers(0, 2))


def dimmed(out):
    """The deeper it lies the less of the day it has: in three flat steps, their edges broken."""
    rows = np.arange(out.height)[:, None] + noise((out.width, out.height), (9, 5), 3) * 5
    lost = np.select([rows < 16, rows < 34, rows < 52], [0, 0.12, 0.24], 0.34)
    out.light[:] = np.where(out.light > 0.1, np.maximum(out.light - lost, 0.1), out.light)

    return out


def crib():
    out = blank(*SIZE)
    # in the gaps one sees through the stack: the shade under each long log, and the end of one at its far side
    for left, right, top, foot, far in ((8, 36, 14, 27, 21), (6, 38, 31, 44, 27), (12, 34, 50, 63, 24)):
        out.light[top:top + 5, left:right], out.ink[top:top + 5, left:right] = 0.1, NEW
        out.light[top:foot, far:far + 5], out.ink[top:foot, far:far + 5] = (0.1, 0.3, 0.24, 0.2, 0.1), NEW

    for i, (left, row, wide, tall) in enumerate(ENDS):
        put(out, end_grain(wide, tall, 80 + i, 0.6 + 0.04 * (i % 3)), NEW, left, row)

    for i, (left, row, long, thick) in enumerate(LONG):
        put(out, board(long, thick, 70 + i * 3, base=0.52 + 0.05 * (i % 2)), NEW, left, row)

    # one that slipped out of the pile, and the wedge that keeps it there
    beam(out, (19, 49), (45, 46), 5.4, NEW, 13, base=0.62)
    put(out, lined(np.array([[0.9] * 7, [0.9] * 7, [0.7] * 7, [0.5] * 7])), NEW, 35, 49)
    dimmed(out)
    roped(out, 13, 9, 45)
    roped(out, 16, 9, 45)

    return patched(out, 5, 7, only=(NEW,), size=2.6)
