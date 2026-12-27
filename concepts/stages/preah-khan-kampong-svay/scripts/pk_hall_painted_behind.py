"""The wall behind him where he lands and in the hall beside it, out of `gal-landing` in the light it is painted in: the pour with
the stones it falls on, what fell from the roof to both sides of it, and the torn end of the hall's wall. The painted pour leans
more than that of the way down, so each course goes sideways as a whole until the two are one, as in `_fall_foot`."""
from functools import cache

import numpy as np

from pk_hall_painted_fall_stones import LIGHT, STONE
from pk_hall_painted_fall_wall import wall
from pk_hall_painted_scene import FIRST, OVER, WIDE, by, dark, put, stone_of, taken, tall
from pk_hall_painted_west_stones import AIR, TOP, joined

PAGE, UP = 'a', -12
# so many columns to the side, and the boxes of its stones
COURSES = (
    (-39, (150, 56, 162, 77)), (-37, (139, 75, 166, 90)), (-35, (131, 88, 166, 98)), (-32, (120, 97, 132, 107)),
    (-50, (61, 9, 90, 23), (90, 9, 125, 23)), (-47, (62, 22, 78, 35), (77, 22, 103, 41)), (-48, (103, 22, 125, 35), (124, 15, 153, 35)),
    (-44, (30, 35, 76, 58), (75, 41, 94, 56)), (-45, (102, 34, 134, 45), (133, 34, 153, 53)), (-43, (93, 44, 134, 62), (133, 51, 152, 63)),
    (-41, (62, 54, 95, 70), (48, 58, 64, 70)), (-39, (48, 68, 68, 80), (67, 69, 95, 84), (94, 61, 128, 84), (127, 61, 151, 77)),
    (-37, (127, 75, 141, 86)), (-36, (39, 79, 72, 99)), (-35, (71, 83, 121, 99), (120, 83, 132, 99)),
    (-32, (20, 97, 48, 112), (46, 98, 100, 112), (99, 98, 122, 112)), (-29, (66, 111, 112, 131), (20, 111, 68, 131)),
)
# the torn end of the hall's wall, and the one box of `gal-landing` it is moved with
HALL_AT, HALL = (-57, 7), (
    (183, 82, 194, 102), (194, 82, 222, 94), (194, 92, 207, 104), (207, 93, 231, 104), (190, 103, 221, 117), (220, 104, 240, 117),
    (205, 116, 249, 131), (183, 117, 206, 131), (190, 131, 215, 144), (214, 131, 233, 144), (228, 130, 249, 144),
)
# two of them stand behind the jars, before the evening: their boxes, and how much of their light they have
BEHIND_THE_JARS, IN_THEIR_SHADE = ((194, 82, 222, 94), (207, 93, 231, 104), (220, 104, 240, 117)), 0.88
# whole stones over the column where the two walls meet, and at the end of the light behind the vault: (box, column, row, kind, how
# much of its light)
BETWEEN = (
    ((110, 0, 133, 10), 112, 86, 'umber', 1.05), ((75, 41, 94, 56), 103, 97, 'umber', 1), ((62, 22, 78, 35), 121, 97, 'brown', 1),
    ((90, 9, 125, 23), 108, 107, 'umber', 0.85), ((320, 10, 334, 24), 112, 120, 'brown', 0.72), ((62, 22, 78, 35), 111, 140, 'umber', 0.9),
    ((133, 51, 152, 63), 104, 2, 'brown', 0.95), ((127, 61, 151, 77), 103, 13, None, 1), ((133, 34, 153, 53), 104, 28, None, 0.8),
)
# what no air is seen through
CLOSED = ((10, -3, 128, 152),)
# the last stones of the way down, the lit one nearer the row where the two pictures meet: (its number there, rows lower)
ACROSS = ((103, 3), (102, 0), (99, 0))
# what fell with the roof, the hindmost first: its box, its outline (from each row on its first and past its last column), and how
# far it is moved
HEAPS = (
    ((20, 107, 78, 131), (-29, -12), ((108, 41, 50), (109, 41, 52), (110, 40, 52), (111, 38, 52), (112, 37, 66), (113, 37, 67),
                                      (114, 37, 68), (117, 25, 68), (118, 24, 68), (121, 24, 74), (122, 24, 75), (123, 24, 76),
                                      (125, 21, 76))),
    ((98, 107, 134, 131), (-29, -12), ((107, 113, 128), (108, 112, 130), (109, 111, 130), (111, 109, 130), (112, 109, 128),
                                       (113, 109, 125), (114, 109, 122), (115, 109, 119), (116, 109, 117), (119, 101, 118),
                                       (121, 100, 119), (122, 98, 119), (126, 98, 133))),
    ((137, 117, 164, 131), (-54, -12), ((117, 151, 161), (118, 150, 162), (119, 146, 163), (120, 145, 163), (121, 139, 163),
                                        (122, 137, 163))),
    ((132, 98, 158, 110), (-43, -11), ((98, 147, 155), (99, 146, 155), (100, 142, 155), (101, 140, 156), (102, 137, 156),
                                       (103, 133, 157), (104, 132, 157), (107, 132, 146), (108, 132, 140), (109, 132, 135))),
    ((118, 107, 152, 126), (-37, -12), ((107, 145, 148), (108, 142, 148), (109, 139, 150), (110, 135, 150), (111, 132, 150),
                                        (112, 129, 151), (113, 126, 151), (114, 123, 151), (115, 120, 151), (116, 118, 150),
                                        (117, 118, 148), (118, 119, 143), (119, 119, 141), (120, 119, 139), (121, 120, 135),
                                        (122, 120, 132), (123, 120, 131), (124, 121, 129), (125, 121, 124))),
)
SHADE, SHADE_OVER_IT = 0.62, 0.8
# where two courses that went to different sides leave a gap in the light, its joint is as light as the painted ones beside it:
# first column, first row, past the last, that light
IN_THE_LIGHT = ((54, 50, 55, 57, 26), (89, 65, 90, 71, 26), (97, 74, 102, 76, 18))


@cache
def behind():
    """Rows `FIRST` to the hall's last, offset 0 first."""
    on = tall()
    on[:OVER] = wall()[FIRST:TOP]
    dark(on, (0, -OVER, WIDE, 0), *CLOSED)
    hall = tall()
    for box in HALL:
        light = IN_THEIR_SHADE if box in BEHIND_THE_JARS else 1
        put(hall, taken(PAGE, box, only=True), box[0] + HALL_AT[0], box[1] + HALL_AT[1], light=light)
    joined(hall)
    own = hall[..., STONE] != AIR
    on[own] = hall[own]

    for box, column, row, kind, light in BETWEEN:
        put(on, taken(PAGE, box, only=True), column, row, kind, light)
    for across, *boxes in COURSES:
        by(on, PAGE, across, UP, *boxes)
    for name, lower in ACROSS:
        stone, column, row = stone_of(wall()[FIRST:], name)
        put(on, stone, column, row - OVER + lower)
        left = on[:OVER, :, STONE] == name
        on[:OVER][left] = (np.median(stone[stone[..., STONE] == -name, LIGHT]) * SHADE_OVER_IT, 0, -name)
    for box, (across, down), outline in HEAPS:
        put(on, taken(PAGE, box, rows=outline), box[0] + across, box[1] + down, shade=SHADE)
    for x0, y0, x1, y1, light in IN_THE_LIGHT:
        gap = on[OVER + y0:OVER + y1, x0:x1]
        gap[gap[..., STONE] <= 0, LIGHT] = light

    return on
