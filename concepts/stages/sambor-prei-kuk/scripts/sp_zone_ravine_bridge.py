"""The Ravine's rope bridge between the rock stack and the east rim: planks on two foot ropes, a hand rope on
either side that sags between lashed posts, and its loose length (`sprites/lake/sambor-prei-kuk-planks.png`:
as it hangs, sagging, falling), the same bridge with its lashings gone.
"""
import numpy as np

from sp_layers_west_kit import HEIGHT, image, rgba
from sp_zone_ravine_drop import drop

ROPE = np.array([(240, 206, 148), (186, 136, 88), (62, 44, 44)], float)
FAR_ROPE = np.array([(156, 124, 96), (110, 88, 78)], float)
POST = np.array([(250, 214, 154), (184, 132, 86), (116, 80, 58), (48, 40, 46)], float)
# a plank's rows from its lit top to its dark underside, in three woods
PLANK = np.array([
    [(244, 212, 156), (190, 142, 92), (158, 112, 74), (112, 78, 58), (56, 46, 48)],
    [(230, 194, 138), (172, 126, 82), (142, 100, 68), (100, 70, 54), (52, 44, 48)],
    [(236, 206, 158), (182, 142, 102), (148, 112, 82), (106, 80, 64), (56, 48, 50)],
], float)
# the picture's left edge stands at zone x 462; its posts stand on the stack and on the rim's lip
WIDE, WALK = 104, 136
LEFT_POST, RIGHT_POST = 12, 87
# where the side gorge under it starts, and its first row
SLOT, UNDER = 17, 138
SOUND = (18, 50)
HAND, SAG = 25, 9


def put(values, x, y, colour):
    if 0 <= y < values.shape[0] and 0 <= x < values.shape[1]:
        values[y, x] = (*colour, 255)


def sagging(x, left, right, sag):
    share = (x - left) / (right - left)

    return round(sag * 4 * share * (1 - share))


def rope(values, ends, top, sag, colours):
    left, right = ends
    for x in range(left, right + 1):
        y = top + sagging(x, left, right, sag)
        twist = (x + y) % 3 == 0
        put(values, x, y, colours[1 if twist else 0])
        put(values, x, y + 1, colours[-1])


def post(values, x, lean):
    """Round timber, two lashings, and a stay from its head to a peg on its own side."""
    for y in range(WALK - 28, WALK + 1):
        for i, colour in enumerate(POST):
            put(values, x + i, y, colour)

    for i in range(4):
        put(values, x + i, WALK - 29, POST[0])

    for y in (WALK - HAND - 1, WALK - HAND + 1, WALK - 4, WALK - 2):
        for i in range(-1, 5):
            put(values, x + i, y, ROPE[0 if i < 2 else 1])

    for step in range(24):
        put(values, x + (4 if lean > 0 else -1) + lean * step // 3, WALK - 23 + step, ROPE[1])


def plank(values, x, y, wide, wood, tilt=0):
    for i in range(wide):
        drop = round(tilt * i / max(1, wide - 1))
        for row, colour in enumerate(PLANK[wood]):
            # its ends are cut, so its first column is lit and its last dark
            shade = 1.08 if i == 0 else 0.7 if i == wide - 1 else 1
            put(values, x + i, y + row + drop, np.minimum(colour * shade, 255))


def hangers(values, columns, foot):
    for x in columns:
        top = WALK - HAND + sagging(x, LEFT_POST + 2, RIGHT_POST + 2, SAG) + 2
        for y in range(top, foot):
            put(values, x, y, ROPE[1])

        for i in (-1, 0, 1):
            put(values, x + i, top - 1, ROPE[0])

        put(values, x - 1, foot - 1, ROPE[0])


def rope_bridge():
    values = np.zeros((HEIGHT, WIDE, 4), float)
    below = rgba(drop())
    values[UNDER:UNDER + below.shape[0], SLOT:SLOT + below.shape[1]] = below
    ends = (LEFT_POST + 2, RIGHT_POST + 2)

    # it goes on behind both posts: started beside one, it hung from the air
    rope(values, ends, WALK - HAND - 3, SAG - 2, FAR_ROPE)
    rope(values, ends, WALK + 4, 3, ROPE)
    hangers(values, range(24, RIGHT_POST, 9), WALK + 1)
    rope(values, ends, WALK - HAND, SAG, ROPE)

    post(values, LEFT_POST, -1)
    post(values, RIGHT_POST, 1)
    x = SOUND[0] - 2
    while x < SOUND[1]:
        wide = 5 + (x * 7) % 3
        plank(values, x, WALK, min(wide, SOUND[1] - x), x % 3)
        x += wide + 1

    return image(values)


# (x, rows down, tilt, wood) of each board of the loose length, as it hangs, as it sags and as it falls;
# 32 wide in the road, its middle on the picture's
FRAME, MIDDLE, LINE = (66, 48), 33, 25
BOARDS = [
    [(0, 0, 0, 0), (6, 0, 1, 1), (12, 1, 0, 2), (18, 0, 0, 1), (24, 1, 2, 0), (31, 0, -1, 2), (38, 2, 3, 1), (45, 0, -1, 0), (51, 0, 1, 2), (57, 0, 0, 1)],
    [(0, 0, 1, 0), (6, 1, 2, 1), (12, 3, 1, 2), (18, 4, 2, 1), (24, 6, 3, 0), (31, 6, -2, 2), (38, 6, 4, 1), (45, 3, -3, 0), (51, 1, -2, 2), (57, 0, -1, 1)],
    [(1, 4, 3, 0), (14, 1, -6, 1), (22, 9, 5, 2), (31, 5, -4, 0), (41, 11, 6, 1), (52, 3, -5, 2)],
]
# where a lashing has parted and its two ends hang, and how long they are
FRAYED = [(20, 6), (29, 9), (37, 5), (46, 8), (8, 6), (58, 7)]


def loose_frame(index):
    values = np.zeros((FRAME[1], FRAME[0], 4), float)
    for x, long in FRAYED:
        for i in range(long + index * 2):
            put(values, x + (i // 4 if x % 2 else -(i // 3)), LINE + 4 + i, ROPE[1 if i < long - 2 else 0])

        put(values, x - 1, LINE + 5 + long, ROPE[0])

    for x, down, tilt, wood in BOARDS[index]:
        plank(values, x, LINE + down, 6, wood, tilt)

    return values


def loose_length():
    return image(np.concatenate([loose_frame(i) for i in range(3)], axis=1))
