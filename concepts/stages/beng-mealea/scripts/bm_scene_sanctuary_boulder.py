"""Two great stones among the heap right behind the court, cut facet by facet: the boulder the hoist's posts stand
before, and a moulded block that leans between the low lamp and the altar. The moon is up to the right of both."""
import numpy as np
from PIL import Image

from bm_inks import MOSS, STONE
from bm_kit_heap_light import patchy
from bm_scene_sanctuary_trees import inside

INKS = {'stone': STONE['heap'], 'moss': MOSS['heap']}
# on the screen's own columns and rows, from what lies behind to what lies before: (ink, step on its ramp, corners)
# the boulder has a back that the moon lies on, a side that looks at it and a face that does not, and it is hollow under that
BOULDER = (
    ('stone', 1.5, ((-20, 113), (8, 110), (30, 113), (29, 141), (22, 164), (-20, 164))),
    ('stone', 2.5, ((-20, 113), (0, 111), (-3, 124), (-10, 133), (-20, 135))),
    ('stone', 2.5, ((17, 112), (30, 113), (29, 131), (24, 127), (22, 118))),
    ('stone', 3.2, ((30, 112), (42, 107), (50, 118), (48, 132), (41, 145), (35, 151), (29, 141))),
    ('stone', 2.5, ((29, 128), (40, 126), (48, 131), (41, 145), (35, 151), (29, 141))),
    ('stone', 4.4, ((-20, 104), (-4, 95), (14, 95), (30, 99), (43, 108), (30, 114), (8, 111), (-20, 114))),
    ('stone', 3.6, ((-20, 109), (4, 106), (18, 108), (30, 114), (8, 111), (-20, 114))),
    ('stone', 0.2, ((-20, 147), (10, 143), (29, 141), (35, 151), (27, 164), (-20, 164))),
    ('stone', 0.9, ((10, 143), (29, 141), (32, 146), (26, 152), (14, 150))),
    ('moss', 2.0, ((-20, 100), (-4, 94), (13, 94), (22, 97), (19, 103), (11, 104), (9, 109), (5, 107), (0, 115), (-3, 108), (-9, 111), (-14, 108), (-20, 110))),
    ('moss', 3.0, ((-20, 99), (-4, 93), (13, 93), (21, 96), (15, 99), (9, 98), (4, 102), (-2, 100), (-8, 104), (-20, 105))),
    # and it creeps down the joint
    ('moss', 1.6, ((17, 110), (21, 108), (29, 111), (28, 115), (25, 114), (25, 121), (22, 126), (20, 119), (21, 114), (18, 114))),
    ('moss', 3.0, ((17, 109), (22, 107), (29, 110), (27, 112), (22, 111), (19, 112))),
    ('stone', 7.0, ((14, 94), (22, 95), (31, 98), (44, 107), (51, 118), (49, 119), (42, 109), (30, 100), (21, 97), (14, 96))),
)
TILTED = (
    ('stone', 1.2, ((175, 156), (192, 146), (212, 180), (212, 190), (190, 190))),
    ('stone', 2.4, ((179, 156), (192, 148), (211, 181), (204, 190), (197, 190))),
    ('stone', 3.6, ((176, 155), (192, 146), (195, 151), (180, 160))),
    ('stone', 4.4, ((191, 146), (193, 146), (212, 179), (212, 184), (209, 178))),
    ('stone', 1.2, ((185, 169), (199, 160), (200, 162), (186, 171))),
)
# cracks run over it in its darkest ink: rows of points
CRACKS = (((23, 113), (20, 120), (25, 128), (22, 135), (25, 142)), ((44, 121), (39, 127), (41, 133)))


def faceted(size, facets, x=0, seed=3):
    """Every facet is one tone, a little worn: here and there its grain goes half a step up or down, in lengths."""
    out = np.zeros((size[1], size[0], 4), np.uint8)
    grain = patchy(size, (8, 3), seed)
    for ink, step, points in facets:
        mask = inside(size, [(column + x, row) for column, row in points])
        steps = np.clip(np.round(step + np.where(grain > 0.5, 0.7, np.where(grain < -0.55, -0.7, 0))), 0, len(INKS[ink]) - 1)
        out[mask, :3] = INKS[ink][steps.astype(int)][mask]
        out[mask, 3] = 255

    return out


def cracked(pixels, lines, x=0):
    out = pixels.copy()
    for line in lines:
        for (from_x, from_y), (to_x, to_y) in zip(line, line[1:]):
            rows = np.arange(from_y, to_y + 1)
            columns = np.interp(rows, (from_y, to_y), (from_x, to_x)).round().astype(int) + x
            held = columns >= 0
            out[rows[held], columns[held], :3] = INKS['stone'][0]
            # its right lip has the moon
            out[rows[held], columns[held] + 1, :3] = INKS['stone'][4]

    return out


def boulder(size, x=0):
    return Image.fromarray(cracked(faceted(size, BOULDER, x, 5), CRACKS, x))


def tilted(size, x=0):
    return Image.fromarray(faceted(size, TILTED, x, 8))
