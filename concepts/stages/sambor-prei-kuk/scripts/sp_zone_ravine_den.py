"""The cleft in the Ravine's west face, by the road in: no lamp in it, only rock gone blue in its own shade
(`dress/ra-den.png`, laid `'behind'`), and the monitor whose den it is, half way in, its tail down over the straw
(`dress/ra-den-tail-0..3.png`).
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_layers_west_kit import image, rgba, strip, turned
from sp_zone_ravine_monitor import DEEP
from sp_zone_ravine_planes import AWAY, GREY
from sp_zone_ravine_stones import stone

WIDE, TALL = 52, 36
HOLE = (20, 31, 43)
# what the day still finds in there: the upper edges of the nearest stones
CAUGHT = np.array([(112, 116, 108), (158, 140, 114)], float)
# (stone, x, foot row, turned, upside down, how deep it lies in the shade): the farthest first
INSIDE = [
    ('long', 12, 12, True, True, 1), ('hump', -6, 27, False, False, 1), ('low', 24, 20, True, True, 1),
    ('wedge', -9, 37, False, False, 0), ('nub', 10, 36, True, False, 0),
]
# the stone at the back that he slips in behind
LAST = ('crag', 35, 40, False, False, 0)

# the den's floor in the tail's own rows, and how many it hangs under that
FLOOR, HANGS = 15, 21
BODY = [(46, 9.4, 2.4), (41, 9, 3.4), (35, 9, 3.6), (30, 9.6, 3.2), (25, 11, 2.3)]
TAIL = [(20, 12.4, 1.8), (16, 13.2, 1.6), (13.4, 15.4, 1.5), (12.4, 19.5, 1.3), (12.8, 24, 1.1), (14.4, 28, 0.9), (17.4, 31, 0.7), (21, 32, 0.5)]
# how far the tail's tip has swung in each frame
SWAY = (-1.4, 0, 1.4, 2.8)
LEG = [(33, 9.6, 2.2), (29.8, 12, 1.5), (29.4, 14.2, 1)]
# its toes on the straw, and the spots down its flank
TOES = [(29, 15), (30, 15), (31, 15), (32, 15), (32, 14), (33, 15), (34, 15)]
SPOTS = [(27, 9), (30, 7), (33, 6), (36, 6), (39, 6), (27, 12), (37, 9)]
# past which column each deeper step of the cleft's shade lies on him, a pixel or two more or less a row
SHADED, UNEVEN = (35, 38, 41), (0, 1, 1, 0, -1, -1, 0, 2, 1)
BAND, SUN = 5, np.array([-0.55, -0.83])
# an old one, darker than the straw he lies on, with pale rings
BACK, FLANK, RING = (184, 166, 122), [(128, 112, 82), (94, 84, 68), (60, 62, 64)], [(240, 216, 150), (206, 174, 108), (150, 122, 80)]


def in_shade(name, x, foot, over, hanging, depth):
    values = rgba(stone(name))
    light = values[..., :3] @ GREY
    steps = np.clip(np.digitize(light, (52, 88, 124, 164)) - depth, 0, 4)
    values[..., :3] = AWAY[steps]
    one = turned(image(values)) if over else image(values)
    one = one.transpose(Image.Transpose.FLIP_TOP_BOTTOM) if hanging else one

    return (one if depth else caught(one), x, foot)


def caught(picture):
    """two rows of the day on what looks up"""
    values = rgba(picture)
    solid = values[..., 3] > 0
    inside = solid & np.roll(solid, 1, axis=0) & (values[..., :3] @ GREY > 60)
    for down, tone in ((0, CAUGHT[1]), (1, CAUGHT[0])):
        for x in range(solid.shape[1]):
            rows = np.nonzero(inside[:, x])[0]
            if len(rows) > 3 and rows[0] < solid.shape[0] * 0.5 and (x * 7 // 5) % 6:
                values[rows[0] + down, x, :3] = tone

    return image(values)


def den():
    values = rgba(strip(WIDE, [in_shade(*one) for one in (*INSIDE, LAST)], height=TALL))
    values[values[..., 3] == 0] = (*HOLE, 255)

    return image(values)


def points(line):
    """close together along a line of (x, y, half its thickness), each with how far along it lies"""
    out, along = [], 0.0
    for (x0, y0, r0), (x1, y1, r1) in zip(line, line[1:]):
        long = np.hypot(x1 - x0, y1 - y0)
        for share in np.arange(0, 1, 0.25 / long):
            out.append((x0 + (x1 - x0) * share, y0 + (y1 - y0) * share, r0 + (r1 - r0) * share, along + long * share))

        along += long

    return np.array(out)


def rounded(values, line, ringed=None):
    """a round limb: lit where it looks up and left, with rings from `ringed` along it on"""
    spots = points(line)
    for y, x in np.ndindex(values.shape[:2]):
        away = np.hypot(spots[:, 0] - x, spots[:, 1] - y) - spots[:, 2]
        near = spots[away.argmin()]
        if away.min() > 0.35:
            continue

        toward = (np.array([x, y]) - near[:2]) @ SUN / max(0.8, near[2])
        step = int(np.digitize(-toward, (-0.62, -0.1, 0.5)))
        ring = ringed is not None and near[3] > ringed and near[3] % BAND < 1.6
        values[y, x] = (*(RING[min(2, step)] if ring else (BACK, *FLANK)[step]), 255)


def edged(values):
    """dark all round, or the straw would run into it"""
    solid = values[..., 3] > 0
    round_it = ndimage.binary_dilation(solid) & ~solid
    values[round_it] = (*DEEP, 255)


def going_in(values):
    """a step bluer and darker the farther in, and gone behind the last stone"""
    for y, row in enumerate(values):
        light = row[:, :3] @ GREY
        for depth, column in enumerate(SHADED):
            here = (np.arange(len(row)) >= column + UNEVEN[y % len(UNEVEN)]) & (row[:, 3] > 0)
            row[here, :3] = AWAY[np.clip(np.digitize(light, (84, 118, 170))[here] + 1 - depth, 0, 4)]

    stone_there = rgba(strip(WIDE, [in_shade(*LAST)], height=TALL))[TALL - 2 - FLOOR:, :, 3] > 0
    hidden = np.maximum.accumulate(stone_there, axis=0)
    values[:len(hidden)][hidden] = 0
    values[:, LAST[1] + 14:] = 0


def tail(swing):
    values = np.zeros((FLOOR + HANGS, WIDE, 4), float)
    last = len(TAIL) - 1
    hung = [(x + swing * max(0, i - 2) / (last - 2), y, half) for i, (x, y, half) in enumerate(TAIL)]
    rounded(values, [*BODY, *hung], ringed=BODY[0][0] - BODY[-1][0])
    for x, y in SPOTS:
        values[y, x] = (*RING[1], 255)

    edged(values)
    leg = np.zeros_like(values)
    rounded(leg, LEG)
    for x, y in TOES:
        leg[y, x] = (*FLANK[0], 255)

    edged(leg)
    values[leg[..., 3] > 0] = leg[leg[..., 3] > 0]
    going_in(values)

    return image(values)


def build():
    return {'ra-den': den(), **{f'ra-den-tail-{i}': tail(swing) for i, swing in enumerate(SWAY)}}
