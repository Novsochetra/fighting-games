"""The old span on its way down, board by board, the stub it leaves on its bank and the heap
it makes on dry ground."""
import numpy as np

from bm_props_bits import beam, splintered
from bm_props_matter import blank, put
from bm_props_parts import patched
from bm_props_wood import board

GREY = 'old_timber'
WIDE = 66
# the three long boards of the walk in pieces
PIECES = ((0, 14), (14, 27), (23, 36), (36, 48), (45, 56), (56, 65))


def lichen(out, seed, count=4):
    return patched(out, seed, count, 'moss', (GREY,), size=2.6)


# how each piece leaves: how far it drops, moves and turns by the end
LOOSE = ((-2, 4, -16), (1, 9, 30), (-1, 5, -34), (1, 13, 20), (2, 8, -24), (3, 4, 28))


def falling(height, top, share, place=0):
    """The deck coming apart: `share` runs from 0, just let go, to 1, every board for itself. Each `place`
    of a run throws its boards about in another order."""
    out = blank(WIDE, height)
    loose = np.roll(LOOSE, place * 2, axis=0) * (1, 1, 1 - 2 * (place % 2))
    sink = 4 + 10 * share
    beam(out, (2, top + 9), (32 - 3 * share, top + 11 + sink), 6, GREY, 3, base=0.54, streak=0.2)
    beam(out, (WIDE - 3, top + 9), (35 + 4 * share, top + 13 + sink), 6, GREY, 4, base=0.54, streak=0.2)
    splintered(out, (33 - 3 * share, top + 11 + sink), (1, 0.4), 2)
    splintered(out, (34 + 4 * share, top + 13 + sink), (-1, 0.4), 3)
    for i, ((left, right), (aside, drop, turn)) in enumerate(zip(PIECES, loose)):
        middle = np.array([(left + right) / 2 + aside * share * 1.6, top + 3 + (3 + drop) * (0.25 + 0.75 * share)])
        angle = np.radians(turn * (0.3 + 0.7 * share))
        reach = np.array([np.cos(angle), np.sin(angle)]) * ((right - left) / 2 - 0.5)
        beam(out, middle - reach, middle + reach, 5.6, GREY, 30 + i + place * 7, base=0.68 - 0.05 * (i % 3), streak=0.26)

    return lichen(out, 13 + place, 3)


def stub(height, top, swing, right=False):
    """What stays on a bank: a torn end of the beam, one board hanging from it by its rope."""
    out = blank(WIDE, height)
    put(out, board(9, 7, 12, base=0.62, streak=0.3), GREY, 0, top)
    beam(out, (0, top + 8), (13, top + 10), 6, GREY, 3, base=0.5)
    splintered(out, (14, top + 10), (1, 0.2), 3)
    for step in range(12):
        x = 9 + round(swing * step / 9)
        out.light[top + 10 + step, x], out.ink[top + 10 + step, x] = (0.8, 0.5, 0.3)[step % 3], 'rope'

    hang = 9 + swing * 1.3
    beam(out, (hang - 1, top + 21), (hang + 3 + swing, top + 31), 5, GREY, 9, base=0.54)
    lichen(out, 4, 2)
    if right:
        out.light, out.ink = out.light[:, ::-1].copy(), out.ink[:, ::-1].copy()

    return out


def lying(height, foot):
    """The boards where they crashed down on dry ground: a low heap that stands on the row `foot`."""
    out = blank(WIDE, height)
    for i, (start, end, thick) in enumerate((
        ((5, 0), (37, -3), 6), ((61, -1), (30, -4), 6), ((14, -5), (26, -1), 5), ((44, -5), (52, 0), 5),
        ((1, 0), (9, 0), 4.6), ((24, 0), (33, 0), 4.6), ((40, 0), (49, 0), 4.6), ((57, 0), (64, -1), 4.6),
    )):
        beam(out, np.add(start, (0, foot - 2)), np.add(end, (0, foot - 2)), thick, GREY, 50 + i, base=0.6 - 0.04 * (i % 3), streak=0.2)

    splintered(out, (38, foot - 4), (1, -0.2), 5)
    out.light[foot + 1:], out.ink[foot + 1:] = np.nan, ''

    return lichen(out, 13, 3)
