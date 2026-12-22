"""What breaks the level underside of the dike the boat lies on: two lumps of its clay that have not let go
yet, and between them the roots the water washed bare, let down all the way to it; the wind stirs them. And how
little of the day falls on what hangs so under a bank."""
import numpy as np

from pd_kit_fields import CLAY
from pd_kit_matter import paint
from pd_zone_fields_clay import body_tones, ringed_dark
from pd_zone_fields_roots import blown, bundle
from pd_zone_fields_tools import blank, picture
from pd_zone_fields_under import hanging

# rows count from inside the clay; its underside is row 10
WIDE, TALL = 66, 60
LUMPS = ((10, 6, 14, 6), (17, 5, 19, 5), (24, 7, 14, 4), (40, 7, 15, 4), (47, 5, 22, 5), (53, 6, 18, 5), (59, 8, 13, 3))
ROOTS = (WIDE, TALL, (((34, 5), (24, 24), (32, 54), 3), ((33, 14), (22, 22), (23, 37), 1.6), ((35, 6), (43, 20), (37, 34), 1.8),
                      ((29, 26), (36, 32), (38, 46), 1.4)), ((32, 53, 3), (23, 37, 2), (37, 34, 3), (38, 45, 2)), ())


def lumps():
    mask = hanging((WIDE, TALL), LUMPS, 61)
    down = np.arange(TALL)[:, None]
    # as dark as the clay round them where they hang from it, and darker the lower they come
    tones = body_tones(WIDE, TALL, 62) - 0.7 - np.clip(down - 9, 0, None) * 0.07
    pixels = paint(np.where(mask, tones, np.nan), CLAY)

    return ringed_dark(pixels, 9)


def hung(sway):
    out = np.asarray(bundle(blown(ROOTS, sway), 63))
    clay = lumps()

    return picture(np.where(out[..., 3:] == 255, out, np.where(clay[..., 3:] > 0, clay, blank(WIDE, TALL))))


def in_its_shade(solid, first, thin=5):
    """The share of the day left on each pixel: a third on what is thin and hangs under row `first`, or a root
    would stand up out of the buffalo's back like a stake."""
    share = np.ones(solid.shape)
    for row in range(first, len(solid)):
        ends = np.flatnonzero(np.diff(np.pad(solid[row].astype(int), 1)))
        for start, end in zip(ends[::2], ends[1::2]):
            if end - start < thin:
                share[row, start:end] = 0.34

    return share


def hang_pieces():
    return {f'fields-hang-{sway}': hung(sway) for sway in range(3)}
