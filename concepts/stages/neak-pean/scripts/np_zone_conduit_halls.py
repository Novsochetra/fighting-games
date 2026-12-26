"""What lies behind the drain wall's openings: rework/d-halls, the drowned halls, in the haze of far away
(`conduit-hall`), and the same once more, almost gone in its own light, for the plate (`conduit-light`).
"""
import numpy as np
from PIL import Image

from np_zone_conduit_cells import art, few

PAINTING_WIDE, TALL = 543, 216
# its water lies where the drain's own openings end
DOWN = 38
# its bays from the middle of one pillar to the next's, once it is turned round, as its day falls to the
# left and all the Conduit's to the right: the arch that leads on, the broken place with the day on a stair
ARCH, DAY = (72, 140), (140, 276)
QUIET = [(276, 343), (343, 412), (412, 480)]
# laid so that the arch stands in the first opening, the day in the sump's and again in the cistern's
ORDER = [QUIET[2], ARCH, QUIET[0], DAY, QUIET[1], QUIET[2], QUIET[0], ARCH, QUIET[1]]
FIRST = 46
# its bricks lose most of their red on the way here
PALED, JADE = 0.62, np.array((0.88, 1.03, 0.98))
HAZE = np.array((126, 166, 152), float)
# (picture, how wide, how far into the haze, its colours)
LAYERS = [('conduit-hall', 600, 0.42, 32), ('conduit-light', 504, 0.8, 16)]
# the halls at both sides of the great roots are darker, so that the roots are the lightest thing on their screen:
# the columns of the picture, and how much of its light it keeps there
DIMMED = [(92, 1), (124, 0.78), (236, 0.78), (262, 0.84), (300, 0.84), (334, 1)]


def hall(name, wide, haze, colours):
    """Over it is the dark of its own vault."""
    painted = art('d-halls', PAINTING_WIDE, 256, False)[:, ::-1]
    row = np.concatenate([painted[:, left:right] for left, right in ORDER], 1)[:, FIRST:FIRST + wide]
    rows = np.clip(np.arange(TALL) - DOWN, 0, painted.shape[0] - 1)
    out = row[rows].copy()
    colour = out[..., :3].astype(float)
    colour += (colour @ (0.3, 0.59, 0.11))[..., None] * PALED * JADE - colour * PALED
    colour = colour * (1 - haze) + HAZE * haze
    if name == 'conduit-hall':
        colour *= np.interp(np.arange(wide), *zip(*DIMMED))[None, :, None]

    out[..., :3] = colour.round()

    return few(out, colours)


def layers():
    return {look[0]: Image.fromarray(hall(*look)) for look in LAYERS}
