"""The strands in the flat of her hair behind her cheek while it is swung: there two locks close over what is between
them, and it would be left as one hard bar of dark."""
import numpy as np
from scipy.ndimage import binary_dilation, label

from bm_ap_curve import line_through, smooth
from bm_ap_inks import CLEAR, FACE_INKS, HAIR_INKS, LINE

ROUND = np.ones((3, 3))
# down to here from the middle of her face her hair lies flat, and below it her locks part
FLAT = 16
# from the middle of her face: each bends forward as the locks below it do
STRANDS = (
    (HAIR_INKS[1], [(-31, 1), (-31, 10), (-29, 20), (-25, 28)]), (HAIR_INKS[3], [(-28, -8), (-28.5, 4), (-27, 16), (-23, 26)]),
    (HAIR_INKS[1], [(-25, -5), (-25, 6), (-24, 16), (-20, 25)]), (HAIR_INKS[3], [(-22, 1), (-22, 9), (-21, 17)]),
)


def shut_in(grid):
    """The dark that hair closes round on every side."""
    out = np.zeros(grid.shape, bool)
    spots, count = label(grid == LINE, ROUND)
    for spot in range(1, count + 1):
        dark = spots == spot
        out |= dark & ~np.isin(grid[binary_dilation(dark, ROUND) & ~dark], (CLEAR, *FACE_INKS)).any()

    return out


def combed(grid, middle):
    left, top = np.min([np.min(points, 0) for _, points in STRANDS], 0).astype(int) + middle
    right, low = np.max([np.max(points, 0) for _, points in STRANDS], 0).astype(int) + middle
    behind = np.zeros(grid.shape, bool)
    behind[top:low, left:right] = True
    dark = grid == LINE
    # and where the two outlines lie side by side one of them is enough
    beside = dark & np.roll(dark, 1, axis=1)
    beside[middle[1] + FLAT :] = False
    grid[(shut_in(grid) | beside) & behind] = HAIR_INKS[2]
    for ink, points in STRANDS:
        for x, y in line_through(smooth(np.array(points) + middle, 40)):
            if grid[y, x] in HAIR_INKS[1:4]:
                grid[y, x] = ink
