"""The hair over the back of her skull in profile, strand by strand: every strand leaves her parting, bends over the
round of her head and falls to her nape, so its shade and the light on it bend with it."""
import numpy as np
from scipy.spatial import cKDTree

from bm_ap_curve import line_through, smooth
from bm_ap_inks import CLEAR, HAIR_INKS
from bm_ap_tilt import turned

# how her skull lies on a head, from the middle of her face with that as big as the others: her `parting` from the
# top of her head to her brow, where each of the strands that leave it `falls` to, from the back of her head to her
# cheek, the row it hangs from there on (`nape`) and the column before which her `fringe` lies over her brow, all of
# it as she looks ahead: where her head `tips` it goes with it
UPRIGHT = dict(parting=((-14, -33), (-8, -31), (-2, -27.5), (2, -23), (4, -18)),
               falls=((-37, -4), (-31, -5), (-24, -6), (-16, -7), (-9, -7)), nape=-8, fringe=-9)
# and the same skull tipped back with her face, so many degrees
THROWN_BACK = {**UPRIGHT, 'tips': -35, 'nape': 2, 'fringe': 99}
# what of her fringe stays on her brow as the rest of it is thrown up, from the middle of her face
STRAYS = tuple((HAIR_INKS[2], spots) for spots in (((-4, -18), (-7, -14), (-9, -10)), ((-5, -18), (-8, -14), (-10, -10)), ((1, -17), (-1, -14), (-2, -12))))
# and as a blow throws it: two long ones fall back across her brow side by side, to her temple and to her lid
CROSSING = ((HAIR_INKS[2], ((-5, -19), (-8, -15), (-10, -10), (-11, -4))), (HAIR_INKS[2], ((0, -17), (-2, -15), (-4, -12), (-6, -8))),
            (HAIR_INKS[3], ((-6, -7), (-7, -6))))
ARCS, DOTS = 80, 90
# a seam of shade or a lighter strand: where across the hair, from and to where along it, and its step of the ramp
# a few of them over the round of her head, and more where they hang
STRANDS = ((0.1, 0.1, 1, 3), (0.27, 0.12, 1, 1), (0.45, 0.08, 1, 3), (0.64, 0.12, 1, 1), (0.84, 0.1, 0.8, 3),
           (0.18, 0.76, 1, 3), (0.36, 0.72, 1, 3), (0.54, 0.74, 1, 1), (0.73, 0.7, 1, 3))
# the band of light lies across them where they bend the most, as on her upright head, on one strand a little further
# than on the next: from and to where along it, one after the other across the hair
SHINES = (
    (0.6, 0.76), (0.57, 0.74), (0.6, 0.7), (0.54, 0.7), (0.57, 0.74), (0.55, 0.68), (0.51, 0.7), (0.56, 0.66), (0.52, 0.69), (0.5, 0.66),
    (0.54, 0.72), (0.52, 0.64), (0.47, 0.66), (0.52, 0.7), (0.5, 0.62), (0, 0), (0.46, 0.62), (0.5, 0.66), (0.48, 0.6), (0, 0), (0.5, 0.62),
)


def placed(points, share):
    """The spots at these shares of a run of points."""
    points = np.array(points, float)
    at = np.linspace(0, 1, len(points))

    return np.column_stack([np.interp(share, at, points[:, side]) for side in (0, 1)])


def arcs(parting, falls):
    """Every dot of every strand, how far across the hair it is and how far along its strand."""
    across = np.linspace(0, 1, ARCS)
    root, end = placed(parting, across), placed(falls, across)
    long = np.hypot(*(end - root).T)[:, None]
    over, down = root + long * (-0.52, -0.1), end + long * (0, -0.42)

    share = np.linspace(0, 1, DOTS)[:, None, None]
    dots = (1 - share) ** 3 * root + 3 * (1 - share) ** 2 * share * over + 3 * (1 - share) * share**2 * down + share**3 * end

    return dots.reshape(-1, 2), np.tile(across, DOTS), np.repeat(share.ravel(), ARCS)


def steps_of(across, along):
    tone = np.full(across.shape, 2)
    for place, start, end, step in STRANDS:
        tone[(np.abs(across - place) < 0.022) & (along > start) & (along < end)] = step

    spans = np.array(SHINES)[np.minimum((across * len(SHINES)).astype(int), len(SHINES) - 1)]
    first, last = spans.T
    lit = (along > first) & (along < last)
    core = (along > first + 0.04) & (along < last - 0.05)

    return np.where(core, 6, np.where(lit, 5, tone))


def strayed(grid, middle, strays):
    out = grid.copy()
    for ink, points in strays:
        for x, y in line_through(smooth(np.array(points, float) + middle, 40)):
            out[y, x] = ink

    return out


def domed(grid, middle, skull, is_open=False):
    """The hair on this side of her parting drawn anew; `is_open` leaves out what lies past it, where the hair of her
    far side is thrown forward out of it."""
    y, x = np.mgrid[: grid.shape[0], : grid.shape[1]]
    x, y = np.moveaxis(turned(np.dstack([x, y]) - middle, -skull.get('tips', 0)), -1, 0)
    along, down = zip(*skull['parting'])
    behind = x < np.interp(y, down, along)
    hair = np.isin(grid, HAIR_INKS)
    on_it = (y < skull['nape']) & behind & ~((y >= down[-1]) & (x > skull['fringe'])) & np.isin(grid, HAIR_INKS[1:])
    dots, across, far = arcs(skull['parting'], skull['falls'])
    _, nearest = cKDTree(dots).query(np.column_stack([x[on_it], y[on_it]]))
    out = grid.copy()
    out[on_it] = np.array(HAIR_INKS)[steps_of(across[nearest], far[nearest])]
    if is_open:
        out[hair & ~behind & (y < down[-1])] = CLEAR
        out[hair & (x > along[-1]) & (y < skull['nape'])] = CLEAR
        # what is left of the very top of it would stand up as a point
        out[hair & (y <= down[0])] = CLEAR

    return out
