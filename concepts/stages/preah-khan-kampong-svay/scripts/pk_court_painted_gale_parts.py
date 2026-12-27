"""The dust of Krut's wings, out of ChatGPT's paintings: loose tongues of the two painted storms, in the lighter tones of the painted dust
devil, as they lie on the floor in the evening sun. All of them point to the left.

    from pk_court_painted_gale_parts import thinned, tongue
"""
from functools import cache

import numpy as np

from pk_court_painted_storm import LEFT, RIGHT, billows
from pk_wall_painted_cut import LUMA, flip, solid

# the storm, the billow of it, and the box it is cut in, in the painting's own columns and rows; and for one that the box cuts at its
# root, how far the point of its own turned outline, which rounds it there, lies past the box
TONGUES = {
    'big': (RIGHT, 1, (213, 57, 306, 112), 22),
    'small': (RIGHT, 2, (222, 118, 268, 138), None),
    'nose': (RIGHT, 7, (209, 209, 254, 231), 14),
    'dart': (LEFT, 4, (166, 184, 216, 206), 12),
    'foot': (LEFT, 5, (98, 189, 190, 215), None),
    # the low ones: the points of other billows, with a root as torn and as thin as the point
    'reed': (LEFT, 2, (150, 99, 199, 110), 0),
    'horn': (RIGHT, 4, (210, 157, 250, 168), 0),
    'claw': (RIGHT, 6, (215, 198, 256, 209), 0),
    'heel': (RIGHT, 7, (209, 217, 254, 228), 0),
    'fold': (RIGHT, 1, (213, 85, 258, 97), 2),
    'chip': (LEFT, 3, (160, 147, 199, 157), 0),
}
# its tones, from the darkest to the lightest of a tongue: on the floor the sun is on the ones too that the storm has in its shade
DUST = np.array([(112, 70, 50), (142, 90, 60), (176, 113, 71), (212, 144, 90), (242, 174, 112)], float)


def toned(piece):
    out, light = piece.copy(), piece[..., :3] @ LUMA
    lit = light[solid(piece)]
    at = np.clip((light - lit.min()) / (lit.max() - lit.min()), 0, 1) * (len(DUST) - 1)
    for channel in range(3):
        out[..., channel] = np.round(np.interp(at, range(len(DUST)), DUST[:, channel]))

    return np.where(solid(piece)[..., None], out, 0)


def rounded(piece, past):
    turned = np.zeros(piece.shape[:2], bool)
    turned[:, past:] = flip(solid(piece))[:, :piece.shape[1] - past]

    return np.where(turned[..., None], piece, 0)


@cache
def tongue(name):
    storm, one, (x0, y0, x1, y1), past = TONGUES[name]
    left, top = storm[1][:2]
    art, number = billows(storm)
    part = np.where((number == one)[..., None], art, 0)[y0 - top:y1 - top, x0 - left:x1 - left]
    part = toned(flip(part) if storm is LEFT else part)

    return part if past is None else rounded(part, past)


def thinned(piece, share):
    """What is left of it once so much of it has gone: its darkest first, and the light on its edge last."""
    light = piece[..., :3] @ LUMA
    needs = np.quantile(light[solid(piece)], share)

    return np.where((light >= needs)[..., None] & solid(piece)[..., None], piece, 0)
