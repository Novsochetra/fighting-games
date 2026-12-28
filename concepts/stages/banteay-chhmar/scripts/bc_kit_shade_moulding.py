"""The gallery's moulded plinth, the walked top of `bc-gallery`, in tones: a slab with a lit edge over a
groove, a roll, a groove and a fillet, in lengths that differ, chipped here and there."""
import numpy as np

from bc_kit_shade_edges import CELL
from bc_kit_shade_lay import lengths
from bc_kit_shade_matter import noise, sheet_of

# the moulding from the walk line down: a slab, its groove, a roll, a groove, a fillet
PROFILE = np.array([7.8, 6.5, 5.3, 5.0, 4.8, 4.2, 2.6, 0.8, 5.9, 4.6, 2.8, 0.8, 4.3, 3.2, 0.6])
# how far each row stands back at an open end
BACK = (0, 0, 0, 0, 0, 0, 1, 3, 1, 1, 2, 3, 2, 2, 2, 3)


def slab_rows(width, seed, joints, random):
    """The moulding's tones: every slab a little lighter or darker and a pixel lower or higher in its
    mouldings, its lit edge worn through here and there."""
    rows = np.repeat(PROFILE[:, None], width, 1)
    wear = noise((max(width, 64), 16), (7, 4), seed)[:, :width][:len(PROFILE)]
    fine = noise((max(width, 64), 16), (4, 3), seed + 1)[:, :width][:len(PROFILE)]
    rows += np.where(wear + 0.5 * fine > 0.42, 0.9, 0) - np.where(wear * 0.6 + fine < -0.6, 1.0, 0)
    rows[0] -= np.where(fine[0] < -0.35, 1.7, 0)
    left = 0
    for wide in joints:
        rows[:, left:left + wide] += random.normal(0, 0.3)
        rows[1:7, left] -= 0.4 if left % 3 else 3.4
        rows[0:7, (left + 1) % width] += 0.7
        rows[2:7, left - 1] -= 1.4
        rows[1:7, left] = np.minimum(rows[1:7, left], 1.2)
        left += wide

    return rows


def broken(rows, spots, seed):
    """Where the roll broke off: the rough heart of the stone in a bite with a shaded head and a lit sill;
    and where the slab's own edge is chipped away, a notch the light falls into."""
    width = rows.shape[1]
    rough = noise((width, 16), (3, 2), seed)
    for x, wide in spots:
        for column in range(wide):
            at, slope = (x + column) % width, min(column, wide - 1 - column)
            foot = 11 if slope > 1 else 9 + slope
            rows[7:foot, at] = 3.0 + (rough[7:foot, at] > 0.3) * 0.9 - (rough[7:foot, at] < -0.45) * 0.9
            rows[7, at], rows[foot, at] = 1.2, 5.0
        rows[8:11, x % width], rows[8:10, (x + wide - 1) % width] = 1.2, 5.2
    for x, wide in ((60, 5), (143, 4), (221, 7), (315, 5), (437, 6), (531, 4), (640, 7), (752, 5)):
        rows[0, x:x + wide], rows[1, x:x + wide - 1] = 3.6, 2.6
        rows[2, x + 1:x + wide - 2], rows[1, x + wide - 1] = 5.8, 6.4

    return rows


def moulding(width, seed, ends=''):
    random = np.random.default_rng(seed)
    out = sheet_of(width, CELL * 2)
    rows = slab_rows(width, seed, lengths(width, (24, 46), random) if width > CELL else [CELL], random)
    if width > CELL:
        rows = broken(rows, ((96, 15), (283, 22), (402, 9), (551, 18), (698, 13)), seed + 5)
    out[CELL:CELL + len(PROFILE)] = rows
    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            turned = out[CELL:, order]
            for row, back in enumerate(BACK[:len(PROFILE)]):
                turned[row, :back] = np.nan
                turned[row, back] += 1.2 if hand == 'l' else -1.8

    return out
