"""The ends of her hair where a stone or a pillar stopped her lash: they have caught on its edge and wind
round it, up and down it and back. The edge is the middle of the frame, at the height of her face, so the
game lays them over the cut end of her hair (render/fighters/hair-at-stone.js)."""
from dataclasses import replace

import numpy as np
from scipy.ndimage import label

from bm_ap_edges import outlined, swept
from bm_ap_inks import CLEAR
from bm_ap_lock import Lock
from bm_ap_mass import draw
from bm_ap_rim import rimmed

SHINE = ((0.0, 0.2, 0.62, 5),)
THREAD = (0.35, 0.1, 0.6, 1)
# the light of the blow is still in the ends of them as they strike, and goes out as they let go (bm_ap_looks)
STRIKES, EBBS = (0.5, 1, 7), (0.66, 1.16, 6)
# five locks, each on its own with the court between it and the next, from her side of the edge to their tips: the upper
# ones have run up along the stone and the lower ones down it, no two of them as far
TIGHT = (
    ((-38, -6), (-16, -6), (-4, -7), (3, -12), (5, -20), (3, -27)),
    ((-40, 3), (-18, 3), (-2, 2), (7, -2), (12, -9), (12, -18), (8, -24)),
    ((-38, 31), (-20, 32), (-9, 36), (-4, 43), (-6, 51), (-12, 56)),
    ((-42, 21), (-20, 21), (-4, 23), (4, 29), (6, 38), (2, 46), (-3, 49)),
    ((-42, 12), (-18, 12), (0, 12), (10, 16), (14, 24), (12, 33), (7, 38)),
)
LOOSE = (
    ((-38, -4), (-18, -4), (-6, -5), (0, -9), (2, -15), (0, -20)),
    ((-40, 5), (-20, 5), (-5, 5), (3, 2), (8, -4), (8, -11)),
    ((-38, 32), (-20, 33), (-9, 38), (-5, 46), (-7, 54), (-12, 59)),
    ((-42, 24), (-22, 25), (-7, 28), (0, 35), (1, 44), (-3, 52)),
    ((-42, 14), (-20, 14), (-3, 16), (6, 21), (9, 29), (7, 38), (3, 43)),
)
LOCKS = [
    Lock(5.6, 2, (THREAD,), SHINE),
    Lock(6.6, 2, (THREAD,), SHINE),
    Lock(5.4, 1, (THREAD,)),
    Lock(6.4, 2, (THREAD,)),
    Lock(7, 2, (THREAD,), SHINE),
]
# the hair of the blow lies level so far below her face
LEVEL = (0, 18)
# they grow out of the hair they lie on: no strand begins under another, and none has a line of its own there
BEGINS = (11, 15, 9, 13, 17, 10, 14, 8, 12, 16)
# what is left of one in so few pixels is no lock
CRUMBS = 14


def begun(grid, middle):
    for row in range(len(grid)):
        grid[row, : middle[0] - BEGINS[row // 2 % len(BEGINS)]] = CLEAR

    pieces, _ = label(grid != CLEAR, np.ones((3, 3)))

    return np.where(np.bincount(pieces.ravel())[pieces] < CRUMBS, CLEAR, grid)


def wound(locks, light):
    def drawn(size, middle):
        grid = np.full(size[::-1], CLEAR)
        for points, lock in zip(locks, LOCKS):
            draw(grid, [np.array(points, float) + middle + LEVEL], [replace(lock, flashes=light)])

        return begun(rimmed(swept(outlined(grid))), middle)

    return drawn


WOUND = [wound(TIGHT, STRIKES), wound(LOOSE, EBBS)]
