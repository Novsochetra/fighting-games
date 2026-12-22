"""Where the Lion Terrace's fallen piers (sp_zone_terrace_rubble.py) may lie: behind whatever stands on the flags, each
offering and tool whole in front of the brick, and on the ledge of the platform's face under the flags' lip.
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import FOLDER
from sp_zone_terrace_face import LOW, base_top

# what stands on the flags between the lions, and where (22-sambor-prei-kuk-terrace-dress.js), and how many of its rows
# lie over their lip (`sink` in sambor-prei-kuk-dress-terrace.js)
STANDING = [
    ('te-joss', 126, 2), ('te-offering', 157, 2), ('te-altar', 186, 3), ('te-garland-stone', 245, 2), ('te-rope-coil', 212, 1),
    ('te-crowbar', 230, 1),
]

# the rows of a drift and its shade that lie over the flags' lip
LIP = 4


def spot_of(column, at, foot):
    """a picture's column in the zone, as the game lays it: turned round for a pier that falls left"""
    x, direction = at

    return x + column - foot[0] if direction > 0 else x + foot[0] - column - 1


def cleared(out, at, foot):
    for name, x, sink in STANDING:
        piece = np.asarray(Image.open(art.GAME / FOLDER / f'dress/{name}.png').convert('RGBA'))[..., 3] > 0
        height, width = piece.shape
        left, top = round(x - width / 2), LOW + sink - height
        for column in range(out.shape[1]):
            across = spot_of(column, at, foot) - left
            if 0 <= across < width and piece[:, across].any():
                rows = np.nonzero(piece[:, across])[0]
                # and none is left in a line along its foot
                for row in [*rows, *range(rows.max() + 1, height - sink + LIP)]:
                    out[foot[1] + top + row - LOW, column] = 0


def ledge(at, foot, width):
    """the base course's sunlit top as a heap takes it: its lowest row in the picture, and how far over that it runs"""
    rows = np.array([foot[1] + base_top(spot_of(column, at, foot)) - LOW for column in range(width)])

    return int(rows.max()), rows.max() - rows
