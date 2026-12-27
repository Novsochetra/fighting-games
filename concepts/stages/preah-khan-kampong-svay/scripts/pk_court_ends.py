"""The ends of the court's paving: a whole slab on a kerb stone, round at its open side, and the small stone in the
corner of a roof."""
import numpy as np

from pk_court_paving import BED, KERB, laid, outlined
from pk_sheet import clear
from pk_sheet_runs import CELL, LIP, over
from pk_sheet_stones import INK, SHADE, SUN, is_dark, mixed


def slab_end(slab, kerb_stone, hands):
    """A whole slab one cell wide on a kerb stone set a little in, round and lined at the open `hands`, a joint at the
    other. The walk row runs to the edge, its line the last of it."""
    part = outlined(np.concatenate([slab, slab[:, -1:]], axis=1)[:, :CELL])
    out = laid(part, clear(KERB + 1, CELL))
    left, right = 'l' in hands, 'r' in hands
    low, high = (2 if left else 1), (CELL - 2 if right else CELL - 1)
    out[LIP + BED + 1:] = 0
    out[LIP + BED + 1:, low - 1:high + 1] = [*INK, 255]
    place = out[LIP + BED + 1:-1, low:high]
    place[:] = over(place, kerb_stone[:, :high - low])
    out = rounded_ends(out, hands).copy()
    if hands != 'lr':
        out[LIP - 1:, CELL - 1 if left else 0] = [*INK, 255]

    return out


def nook(kerb_stone, hand):
    """A small whole kerb stone where a roof one course thick meets a wall, so the kerb over a cave is not cut."""
    half = CELL // 2
    out = clear(CELL, CELL)
    out[half:, :half] = [*INK, 255]
    place = out[half:half + KERB, 1:half - 1]
    place[:] = over(place, kerb_stone)

    return out if hand == 'l' else np.roll(out, half, 1)


def rounded_ends(cell, hands='lr'):
    out = cell
    for hand in hands:
        out = rounded_end(out, hand) if hand == 'l' else rounded_end(out[:, ::-1], hand)[:, ::-1]

    return out


def rounded_end(cell, hand):
    """The slab's left end worn round, lit warm if it is truly the right one, dusky if not."""
    out = cell.copy()
    colour, share = (SUN, 0.5) if hand == 'r' else (SHADE, 0.42)
    for row, (gone, line) in {LIP - 2: (3, 0), LIP - 1: (1, 2), **{LIP + i: (0, 1) for i in range(BED)}, LIP + BED: (1, 1)}.items():
        out[row, :gone] = 0
        out[row, gone:gone + line] = [*INK, 255]
        rock = np.zeros(out.shape[:2], bool)
        rock[row, gone + line:gone + line + 2] = row < LIP + BED and row >= LIP
        rock &= ~is_dark(out)
        out = mixed(out, rock, colour, share)

    return out
