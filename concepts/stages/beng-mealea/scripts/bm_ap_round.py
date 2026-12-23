"""The top of her skull as a round one: the painter planed it flat, and a head that is all hair and face then looks cut
out of stone. Each of her upright heads gets the round of a skull under its hair, the same few combed strands over
it and her parting carried up to the new top; the band of light he painted there stays."""
import numpy as np
from scipy.ndimage import binary_dilation

from bm_ap_curve import line_through, smooth
from bm_ap_dome import arcs, placed
from bm_ap_inks import CLEAR, HAIR_INKS, LINE

# from the middle of her face: the middle of the round, how wide and how high it is, her `parting` from the top of it to
# her brow and where the strands over the near side of it fall to
CALM = dict(round=(-8, -13, 23.4, 23.4), parting=((-7, -36), (-3, -32), (2, -26)), falls=((-30, -6), (-24, -5), (-17, -7), (-9, -14)))
DRIFT = dict(round=(-8, -11, 26, 26), parting=((-6, -36), (-1, -32), (4, -25)), falls=((-33, -6), (-26, -4), (-19, -7), (-11, -14)))
SIDE = dict(round=(-13.5, -11.5, 23.5, 26.5), parting=((-9, -37), (-3, -31), (4, -20)), falls=((-34, -10), (-28, -6), (-20, -8), (-12, -12)))
TURNED = {**DRIFT, 'round': (-10.5, -11, 23.5, 26)}
FRONT = dict(round=(-3.5, -13, 22.4, 23.4), parting=((-6, -36), (-5, -33)), falls=())
# across her hair, and lighter or darker than it
COMBED = ((0.16, 3), (0.36, 1), (0.56, 3), (0.78, 1))
# the painter's line and the light just inside it are so many pixels deep, and so far is what is added to it
DEEP, ADDED = 2, 4
ROUND = np.ones((3, 3))


def filled(grid, middle, disc):
    """The round of her skull closed over the flat one: his line and the light along it go in under it."""
    x, y = np.meshgrid(np.arange(grid.shape[1]) - middle[0], np.arange(grid.shape[0]) - middle[1])
    left, top, wide, high = disc
    within = (((x - left) / wide) ** 2 + ((y - top) / high) ** 2 <= 1) & (y < top)
    grown = within & (grid == CLEAR) & binary_dilation(np.isin(grid, HAIR_INKS), ROUND, ADDED)
    under = binary_dilation(grown, ROUND, DEEP) & within & np.isin(grid, (LINE, *HAIR_INKS[4:]))

    return np.where(grown | under, HAIR_INKS[2], grid)


def combed_over(grid, middle, skull):
    """A few strands over the near side of it, only where her hair is plain."""
    dots, across, far = arcs(skull['parting'], skull['falls'])
    for place, step in COMBED:
        strand = dots[(np.abs(across - place) < 0.008) & (far > 0.1)]
        for x, y in line_through(strand + middle):
            if grid[y, x] == HAIR_INKS[2]:
                grid[y, x] = HAIR_INKS[step]


def topped(grid, middle, skull):
    out = filled(grid, middle, skull['round'])
    if skull['falls']:
        combed_over(out, middle, skull)

    for x, y in line_through(smooth(placed(skull['parting'], np.linspace(0, 1, 5)) + middle, 40)):
        if out[y, x] in HAIR_INKS[1:]:
            out[y, x] = LINE

    return out
