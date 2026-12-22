"""The far light of the Ravine's painted gorge (`sp_zone_ravine_gorge.py`): its second mesa turned round, as the painting
has the sun on that one's right, and the loose dashes of its pale cliffs run together into broad faces.
"""
import numpy as np
from scipy import ndimage

from sp_zone_ravine_mesa import nearer

# the column of the painting the mesa is turned about, how far from it, its first row and the last of its skirt
AXIS, REACH, HEAD, SKIRT = 68, 66, 22, 58
# the rows between which the turned skirt runs out over the shelf before it, a bed at a time
SHELF = (50, 55)
# (left, top, right, bottom) of what stands before the mesa: the brick cone, the scrub and the left tree
BEFORE_IT = [(60, 35, 82, 62), (0, 44, 134, 62), (0, 22, 24, 62)]
# past this column the painting's left tree stands in what is turned round: there the shaded slope is laid by hand, from
# this row down, so many columns further at each
BOUGHS, FROM, FALL = 110, 45, (1, 3, 6, 9, 11, 15, 18, 20, 24)
# where the pale cliffs stand, and how few pixels of one tone are a loose dash there: fewer on the mesas' own caps. A
# crack or an edge, this many rows tall, is none
CLIFFS, CAPS, LOOSE, FEW, UPRIGHT = (24, 104), 46, 6, 4, 3


def before(values):
    inside = np.zeros(values.shape[:2], bool)
    for left, top, right, bottom in BEFORE_IT:
        inside[top:bottom, left:right] = True

    return nearer(values) & inside


def filled(values, gone):
    _, (rows, columns) = ndimage.distance_transform_edt(gone, sampling=(3, 1), return_indices=True)

    return values[rows, columns]


def skirt_end(chance):
    """the last row of the skirt over each column: level for a few pixels, then a bed up or down"""
    ends, row = [], SHELF[0] + 2
    while len(ends) < 2 * REACH:
        ends += [row] * int(chance.integers(5, 15))
        row = int(np.clip(row + chance.choice((-2, -1, 1, 2)), *SHELF))

    return np.array(ends[:2 * REACH])


def buttressed(clean):
    """the shaded face is no flat sheet: its buttresses look up at the sky, each a little aside at every bed"""
    rows, columns = np.indices(clean.shape[:2])
    across = (columns + np.array((0, 1, 1, 2, 3, 2))[rows // 5 % 6]) % 29
    lit = np.isin(across, (2, 3, 4, 5, 13, 14, 21, 22, 23)) & (rows > 4 + across % 5) & (rows < 25 + across % 4)
    blue = (clean[..., 0] < 132) & (clean[..., 2] > clean[..., 0] + 40)
    clean[lit & blue] *= 1.16


def sun_on_its_left(values, sky):
    """`sky` is where nothing was painted: the turned mesa has its own line before it"""
    span = slice(AXIS - REACH, AXIS + REACH)
    stays = before(values)[HEAD:SKIRT, span]
    part, open_ = values[HEAD:SKIRT, span], sky[HEAD:SKIRT, span]
    clean = filled(part, ndimage.binary_dilation(stays, iterations=2) & ~open_)[:, ::-1]
    shown = ~open_[:, ::-1] & ~stays
    shown &= np.arange(HEAD, SKIRT)[:, None] <= skirt_end(np.random.default_rng(5))[None]
    beyond = REACH + BOUGHS - AXIS
    shown[:, beyond:] = False
    for down, out in enumerate(FALL):
        row = FROM + down - HEAD
        clean[row, beyond:] = clean[FROM - HEAD, beyond - 24]
        shown[row, beyond:beyond + out] = shown[row, beyond - 1]

    buttressed(clean)
    part[shown] = clean[shown]
    sky[HEAD:SKIRT, span] = open_[:, ::-1] & ~stays | open_ & ~shown


def pale(values):
    light = values[..., :3].mean(axis=2)
    inside = (light > 122) & (abs(values[..., 0] - values[..., 2]) < 98) & (values[..., 3] > 0)
    inside[:CLIFFS[0]] = inside[CLIFFS[1]:] = False

    return inside


def broad(values):
    """`values` in the picture's last tones: each loose dash takes the tone most of its neighbours have"""
    tones, tone = np.unique(values[..., :3].reshape(-1, 3), axis=0, return_inverse=True)
    tone = tone.reshape(values.shape[:2])
    inside = pale(values)
    for one in np.unique(tone[inside]):
        labels, count = ndimage.label((tone == one) & inside)
        many = np.bincount(labels.ravel(), minlength=count + 1)
        for label, box in enumerate(ndimage.find_objects(labels), 1):
            loose = LOOSE if box[0].start > CAPS else FEW
            if many[label] < loose and box[0].stop - box[0].start < UPRIGHT:
                settle(tone, inside, labels, label, box)

    values[..., :3] = tones[tone]


def settle(tone, inside, labels, label, box):
    around = tuple(slice(max(0, side.start - 1), side.stop + 1) for side in box)
    dash = labels[around] == label
    ring = ndimage.binary_dilation(dash, np.ones((3, 3))) & ~dash & inside[around]
    if ring.any():
        tone[around][dash] = np.bincount(tone[around][ring]).argmax()
