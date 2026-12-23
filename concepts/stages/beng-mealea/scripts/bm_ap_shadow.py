"""The shade her face throws on the hair of her far side as that is thrown forward past it: without it the hair would
seem to grow out of her nose and lips."""
import numpy as np

from bm_ap_inks import CLEAR, FACE_INKS, HAIR_INKS, LINE

# how deep the dark of it is beside her brow, her nose, her lips and her chin: the row from the middle of her face,
# and so many pixels of it past her line
DEEP = ((-18, 1), (-8, 2), (2, 5), (10, 8), (20, 10), (26, 6))
EDGE = 2
# a strand of it lets the light in a little sooner than the next, two rows a strand
RAGGED = (0, 2, -1, 1, 3, 0, -2, 2)


def shaded(grid, face, corner, middle):
    """The hair on the grid as it lies behind a head laid there next, its `face` with its corner at that spot."""
    left, top = corner
    out = grid.copy()
    skin = np.isin(face, FACE_INKS)
    ends = {top + y: left + np.nonzero(row)[0].max() for y, row in enumerate(skin) if row.any()}
    lowest = max(ends)
    for y in range(min(ends), lowest + 5):
        edge = ends.get(y, ends[lowest] - 2 * (y - lowest))
        rows, depths = zip(*DEEP)
        deep = round(np.interp(y - middle[1], rows, depths)) + RAGGED[(y // 2) % len(RAGGED)] * (y - middle[1] > -4)
        for x in range(edge - 6, min(edge + EDGE + max(deep, 0) + 1, grid.shape[1])):
            if out[y, x] != CLEAR:
                out[y, x] = LINE if x <= edge + EDGE else min(out[y, x], HAIR_INKS[1])

    return out
