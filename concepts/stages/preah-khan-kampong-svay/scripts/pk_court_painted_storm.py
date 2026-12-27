"""The storm at both ends of the Garuda Court, as it is painted: the one of `court-more-2` for the right end and, turned to come in from the
right as the game draws it, the one of `court-storm` for the left. Each falls into the billows that the painter laid one over the other;
`pk_court_painted_storm_*` move those, each by whole pixels of its own.

    from pk_court_painted_storm import billows
"""
from functools import cache

import numpy as np

from pk_road_painted_own import off_the_key
from pk_wall_painted_cut import LUMA, flip, solid
from pk_wall_painted_tones import calmed

# the tone of a pixel is that of all pixels with about its light: so many steps of light make one tone
TONE = 9
# how far from the line it is given by the upper edge of a billow is looked for, and how much lighter than what is over it it has to be
NEAR, LIT = 4, 7
# a pixel with fewer neighbours of its own tone is the paint's grain
LONELY = 4
# each storm: its sheet, its box, the row of its foot, and the upper edges of its billows from the hindmost to the foremost, each as
# (column, row) of the painting from its left to its right end
RIGHT = ('court-more-2', (205, 8, 416, 233), (
    ((213, 94), (222, 91), (230, 87), (240, 83), (244, 80), (257, 80), (262, 72), (267, 67), (276, 66), (281, 61), (288, 58), (297, 57),
     (305, 59), (312, 62), (320, 67), (329, 74)),
    ((222, 132), (235, 126), (250, 126), (258, 123), (266, 120)),
    ((304, 107), (304.5, 93), (313, 84), (322, 80), (328, 80), (329, 73), (333, 67), (345, 63), (355, 61), (362, 66), (370, 65), (375, 55),
     (378, 49), (386, 43), (397, 42), (404, 38), (416, 41)),
    ((210, 163), (218, 158), (232, 155), (237, 149), (248, 146), (249, 138), (254, 132), (262, 128), (268, 125), (271, 114), (277, 109),
     (285, 107), (295, 107), (299, 111), (305, 107)),
    ((296, 141), (301, 130), (312, 124), (325, 121), (331, 116), (345, 115), (352, 118), (357, 108), (365, 102), (380, 100), (388, 103),
     (392, 97), (400, 93), (410, 93), (416, 95)),
    ((212, 204), (226, 199), (236, 197), (242, 192), (250, 190), (260, 190), (264, 193), (270, 195), (276, 193), (278, 186), (288, 180),
     (292, 175), (300, 173), (308, 174), (318, 178), (322, 181), (329, 180), (331, 174), (338, 169), (352, 168), (355, 160), (365, 155),
     (376, 153), (386, 156), (395, 162), (405, 161), (416, 161)),
    ((209, 226), (220, 221), (236, 217), (242, 212), (250, 210), (258, 220), (270, 218), (283, 218), (291, 213), (296, 210), (304, 208),
     (312, 211), (320, 214), (334, 213), (338, 207), (346, 204), (356, 206), (362, 209), (368, 204), (378, 201), (390, 201), (396, 207),
     (410, 209), (416, 209)),
))
LEFT = ('court-storm', (10, 17, 220, 219), (
    ((32, 47), (38, 41), (50, 39), (60, 36), (70, 37), (76, 38), (84, 36), (92, 37), (98, 43), (102, 50), (105, 58), (108, 64), (114, 62),
     (122, 63), (128, 67), (134, 74)),
    ((125, 92), (130, 85), (138, 82), (146, 81), (154, 84), (159, 90), (164, 95), (167, 101), (172, 100), (185, 99), (190, 103), (196, 104),
     (202, 105)),
    ((11, 90), (22, 84), (36, 80), (44, 73), (56, 72), (63, 76), (66, 83), (80, 83), (87, 88), (91, 96), (92, 103), (102, 104), (108, 110),
     (111, 120), (121, 121), (127, 126), (133, 128), (137, 134), (146, 131), (156, 131), (163, 137), (167, 142), (176, 141), (182, 147),
     (190, 150), (205, 152)),
    ((11, 133), (25, 126), (34, 121), (46, 122), (52, 125), (58, 132), (60, 141), (74, 140), (82, 144), (85, 149), (90, 148), (101, 148),
     (107, 153), (111, 160), (113, 165), (120, 162), (126, 160), (134, 161), (141, 167), (146, 171), (152, 170), (159, 174), (164, 178),
     (171, 181), (174, 188), (184, 192), (192, 190), (198, 193), (201, 196), (215, 197)),
    ((30, 198), (50, 188), (66, 180), (82, 179), (92, 187), (96, 194), (104, 200), (110, 204), (118, 204), (122, 197), (130, 191), (140, 190),
     (150, 195), (162, 200), (172, 204), (178, 209), (189, 213)),
))


def toned(art):
    """Flat tones, each the middle of all that is about as light: the paint's own grain is no cloud."""
    out, there = art.copy(), solid(art)
    step = calmed((art[..., :3] @ LUMA // TONE).astype(int), there.astype(int), rounds=4, least=LONELY)
    for one in np.unique(step[there]):
        mask = there & (step == one)
        out[mask, :3] = np.round(np.median(art[mask, :3], 0))

    return out


def edge_of(light, line, box):
    """The row a billow begins on in each column, and past the last row where it is not."""
    x0, y0, x1, y1 = box
    across, down = np.arange(x0, x1), np.array(line).T
    rows = np.round(np.interp(across, *down)).astype(int) - y0
    step = np.diff(light, axis=0, prepend=light[:1])
    for column, row in enumerate(rows):
        first = max(row - NEAR, 0)
        near = step[first:row + NEAR + 1, column]
        if len(near) and near.max() > LIT:
            rows[column] = first + near.argmax()
    # one column that found another line is no part of the edge
    rows = np.median(np.stack([np.roll(rows, by) for by in range(-2, 3)]), 0).astype(int)

    return np.where((across >= line[0][0]) & (across <= line[-1][0]), rows, y1 - y0)


@cache
def billows(storm):
    """The whole storm, and which billow each of its pixels belongs to: 0 the hindmost."""
    name, box, lines = storm
    art = toned(off_the_key(name, box))
    light = np.where(solid(art), art[..., :3] @ LUMA, 0)
    down = np.arange(art.shape[0])[:, None]
    number = np.zeros(art.shape[:2], int)
    for one, line in enumerate(lines, 1):
        number[down >= edge_of(light, line, box)] = one
    number[~solid(art)] = -1

    return art, number


def coming_in(storm):
    """The same as if it came in from the right, as the game draws both."""
    art, number = billows(storm)

    return (flip(art), flip(number)) if storm is LEFT else (art, number)
