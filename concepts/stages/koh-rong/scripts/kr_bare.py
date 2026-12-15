"""The three covers as they stand once their raider has leapt and thrown off their loose part
(round-7 review row 15): the hut without the mat hung in its door, the sail frame with only torn
scraps of its sail left on the spar and the pole, and the crate stack without its tarp. Same size
and anchor as the covers, so the drawer swaps one for the other in place.
"""
import numpy as np

from kr_cut import array, picture

DOOR = (38, 28, 48, 47)
INSIDE = ((26, 20, 24), (40, 30, 30))
FRAME = ((44, 64, 76), (66, 92, 104), (104, 132, 142))


def hut_bare(hut):
    # the door's mat is gone: the dark inside of the hut, a little lighter toward its floor
    values = array(hut)
    left, top, right, bottom = DOOR
    for y in range(top, bottom):
        share = (y - top) / (bottom - top)
        values[y, left:right, :3] = np.array(INSIDE[0]) * (1 - share) + np.array(INSIDE[1]) * share
    values[top, left:right, :3] = INSIDE[0]
    values[bottom - 2:bottom, left + 2:left + 5, :3] = (70, 52, 40)

    return picture(values)


def sail_bare(sail, seed=3):
    # the canvas is torn away: ragged scraps stay along the spar and the pole, their torn edges dark
    values = array(sail)
    rng = np.random.default_rng(seed)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    lum = values[..., :3].mean(axis=2)
    cloth = (values[..., 3] > 0) & (((red > blue + 12) & (lum > 80)) | (lum > 130))
    height, width = cloth.shape
    for x in range(width):
        rows = np.nonzero(cloth[:, x])[0]
        if not len(rows):
            continue
        keep = rows[0] + int(rng.integers(2, 7))
        for y in rows:
            if y >= keep:
                values[y, x, 3] = 0
        values[min(keep - 1, height - 1), x, :3] *= 0.55
    for y in range(height):
        columns = np.nonzero(cloth[y])[0]
        if len(columns):
            scrap = columns[0] + int(rng.integers(2, 5))
            values[y, columns[0]:scrap, 3] = np.where(cloth[y, columns[0]:scrap], 255, values[y, columns[0]:scrap, 3])

    return picture(values)


def crates_bare(crates, stack=(2, 29), lid=6, take=14):
    # the tarp is gone: the stack's own cage and sacks carried up to its top, under a framed lid
    values = array(crates)
    left, right = stack
    out = values.copy()
    out[:take, left:right, 3] = 0
    out[lid:take, left:right] = values[take:take + (take - lid), left:right]
    out[lid, left:right, :3] = FRAME[1]
    out[lid, left:right, 3] = 255
    out[lid - 1, left:right, :3] = FRAME[2]
    out[lid - 1, left:right, 3] = 255
    for post in (left, (left + right) // 2, right - 1):
        out[lid:take, post, :3] = FRAME[0]
        out[lid:take, post, 3] = 255

    return picture(out)


def bare(covers):
    return {
        'hide-hut-bare': hut_bare(covers['hide-hut']),
        'hide-sail-bare': sail_bare(covers['hide-sail']),
        'hide-crates-bare': crates_bare(covers['hide-crates']),
    }
