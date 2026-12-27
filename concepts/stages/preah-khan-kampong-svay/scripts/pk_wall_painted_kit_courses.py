"""Which stones of `wall-face-2` the fill of the kit `pk-wall` is laid of: (stone, column, row of the fill), `-` before a
stone's number for one turned over, and at its end how many columns wider and rows higher it is than painted. The fill
goes round after 512 columns and 160 rows, and its row 55 lies on the world's row 216, where the zone's picture ends as
the ride goes down past it."""

# the painted wall's own lowest stones between the breach and the hole, each where it lies in the picture, so that they go on
# past its last row to their own worn foot; before the stone, how much of its light it has there
GOES_ON = [
    (0.67, 49, 272, 41), (0.67, -14, 239, 54), (0.67, 68, 339, 44), (0.83, 72, 360, 44, 1, 0), (0.83, 58, 382, 48, -6, 0),
    (0.6, 1, 415, 45, 4, 2), (0.6, 48, 441, 40, 6, 0), (0.6, 26, 26, 43, 8, 0),
]

COURSES = [
    # rows 57 to 83, and what stands beside those that go on
    (25, 36, 64, 0, 2), (-51, 112, 61), (63, 176, 59), (69, 198, 60), (73, 235, 66, 0, 2), (38, 308, 68), (-12, 327, 66),
    (10, 342, 60, 0, 7), (-33, 395, 70, 0, 2), (-64, 430, 58), (66, 442, 64, 0, 4), (61, 482, 65),
    (-27, 65, 42), (12, 111, 40), (-15, 239, 38), (-13, 128, 38), (-26, 197, 38),
    # rows 88 to 106: the foot lies over them where he falls past, so none begins before it
    (-54, 24, 88), (73, 67, 88), (-72, 139, 89), (13, 160, 88), (-28, 229, 88), (43, 271, 89), (74, 312, 88), (30, 375, 88),
    (-26, 426, 88), (-73, 464, 88),
    # rows 106 to 129
    (-28, 25, 110), (61, 67, 109), (-59, 132, 107), (58, 211, 108), (21, 259, 106), (23, 329, 106), (22, 352, 107),
    (50, 418, 107), (3, 478, 107), (-20, 4, 110),
    # rows 130 to 149
    (30, 14, 131), (75, 65, 134), (-41, 119, 132), (-43, 148, 133), (-31, 189, 133), (-26, 242, 131), (-74, 280, 132),
    (-73, 343, 132), (28, 415, 130), (13, 457, 131),
    # rows 150 to 176
    (39, 0, 152), (-21, 37, 153), (18, 107, 152), (-48, 217, 151), (-19, 311, 152), (-49, 389, 151), (6, 457, 150),
    # rows 17 to 36
    (20, 12, 17), (-31, 33, 20), (-66, 86, 17), (-74, 125, 19), (-28, 188, 17), (-30, 230, 18), (75, 281, 21),
    (41, 335, 19), (-13, 364, 18), (26, 433, 18), (31, 471, 20),
]

# the foot under it all: one quiet course of low stones, (stone, row), two columns of joint between them. Some reach past its
# last row, 48, in among those that hang under it, so that the two do not meet in one straight line
FOOT = [
    (40, 34), (12, 34), (15, 34), (44, 32), (53, 34), (25, 33), (14, 35), (33, 34), (64, 33), (8, 35), (71, 34), (68, 35),
    (-15, 35), (-28, 33), (65, 32), (52, 35), (-25, 33), (-8, 34),
]

# what hangs under the foot: (stone, the row past its last one). The low ones among them are seen whole, upper edge and all
FRINGE = [
    (5, 22), (46, 19), (34, 18), (26, 13), (25, 21), (72, 23), (33, 11, -6, 0), (41, 19), (65, 21), (39, 24), (38, 20), (54, 16),
    (52, 20), (37, 18), (23, 22), (66, 20), (16, 16), (-71, 17),
]
