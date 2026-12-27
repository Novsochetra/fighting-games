"""The land behind the Laterite Road on the way into the lake's afternoon (`road/painted-far-late`), and the same with its heap of cloud
gone (`road/painted-far-last`), so that none of it lies over the lake's sun: out of the same land at noon (`pk_road_painted_far.py`,
which saves them all).
"""
import numpy as np

from pk_wall_painted_cut import LUMA, there_and_back

# the first row of the fields
FIELD = 103
# the sky's colour at these rows, and the fields' light
LATE_AT, LATE_SKY = (0, 50, 75, 103), ((146, 166, 153), (190, 185, 148), (212, 187, 140), (254, 205, 143))
LATE_CLOUD, LATE_FIELD, MOST = (252, 222, 172), (1.0, 0.93, 0.8), 0.8
# the first column of the cloud, the row where the trees begin, and columns with nothing but open sky over them
CLOUD, TREES, OPEN = 250, 77, (56, 99)
# the sky beside it is a little darker: its tone is that of so many columns, and is gone after so many
BESIDE, EVEN = 8, 90


def later(land):
    """Every pixel keeps how much lighter or darker it is than the open sky of its row, and takes the new sky's colour."""
    out, light = land.copy(), land[..., :3] @ LUMA
    rows = np.arange(FIELD)
    sky = np.stack([np.interp(rows, LATE_AT, tone) for tone in np.array(LATE_SKY, float).T], -1)[:, None]
    open_sky = np.interp(rows, (0, 34, 62, 80), np.median(light[(0, 34, 62, 73), :], 1))[:, None]
    share = 1 + (light[:FIELD] / open_sky - 1) * MOST
    out[:FIELD, :, :3] = np.minimum(sky * share[..., None], LATE_CLOUD)
    out[FIELD:, :, :3] *= LATE_FIELD

    return out


def without_its_cloud(land):
    """The open sky goes on over where the cloud was, turned over each time."""
    out, (first, past) = land.copy(), OPEN
    sky = land[:TREES, there_and_back(past - first, land.shape[1] - CLOUD) + first]
    apart = land[:TREES, CLOUD - BESIDE:CLOUD].mean(1, keepdims=True) - sky[:, :BESIDE].mean(1, keepdims=True)
    share = np.interp(np.arange(sky.shape[1]), (0, EVEN), (1, 0))[None, :, None]
    out[:TREES, CLOUD:] = sky + apart * share

    return out
