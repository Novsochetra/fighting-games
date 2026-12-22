"""What people have set before the lions (`dress/te-joss.png`, `te-offering.png`, `te-garland-stone.png`): a clay pot of sand
with six joss sticks burning in it, a low dish of fruit with four more stuck behind it, and a stone hung with
marigolds, each up on a low stone of its own (sp_zone_terrace_altars.py). Every stick is a line of its own, red-brown
with its sunlit side pale and an ember at its tip. The foot row is the one over the walk line, so nothing lies over the
flags' lit lip.
"""
import numpy as np
from PIL import Image

from sp_art import GAME
from sp_zone_terrace_altars import altar
from sp_zone_terrace_growth import along
from sp_zone_terrace_stone import Paint

STICK = [(206, 124, 84), (158, 82, 62)]
EMBER = [(255, 214, 120), (240, 122, 58)]
CLAY = [(238, 170, 118), (212, 128, 82), (178, 94, 62), (134, 72, 58), (88, 70, 72), (58, 74, 84)]
SAND = [(250, 234, 196), (222, 198, 156), (172, 152, 128)]
LINE = (54, 68, 80)
MANGO = [(255, 228, 132), (246, 190, 82), (222, 142, 60), (164, 100, 62)]
COCONUT = [(206, 206, 132), (158, 166, 92), (112, 126, 78), (74, 98, 84)]
BANANA = [(250, 226, 128), (222, 184, 84), (166, 130, 74)]
DISH = [(232, 206, 128), (176, 154, 92), (116, 116, 84), (66, 88, 92)]
LEAF = [(168, 172, 104), (118, 132, 80), (76, 100, 82)]


def sticks(paint, foot, tips, spread):
    """joss sticks fanned out of one place, those on the sun's side the paler"""
    for i, (x, y) in enumerate(tips):
        start = (foot[0] + round((i - (len(tips) - 1) / 2) * spread), foot[1])
        for column, row in along([start, (x, y)]):
            paint.put(column, row, STICK[0 if i < len(tips) / 2 else 1])

        paint.put(x, y, EMBER[1])
        paint.put(x, y - 1, EMBER[0])


def ball(paint, box, ramp, tilt=0.0):
    """a round thing lit from the upper left, with no dark line round it"""
    x0, y0, wide, tall = box
    for row in range(tall):
        for column in range(wide):
            x, y = (column + 0.5) / wide * 2 - 1, (row + 0.5) / tall * 2 - 1
            if x * x + y * y > 1.02:
                continue

            light = x * 0.8 + y + tilt
            step = 0 if light < -0.62 else 1 if light < 0.18 else 2 if light < 0.82 else 3
            paint.put(x0 + column, y0 + row, ramp[min(step, len(ramp) - 1)])


# the pot's sides, row by row from its rim: (left, right)
POT = [(5, 15), (6, 14), (4, 16), (3, 17), (3, 17), (3, 17), (4, 16), (5, 15), (6, 14)]
# its sticks end under the plinth's top, 24 over the flags, so none of them crosses the sleeping lion's paw
TIPS = [(1, 5), (4, 3), (8, 1), (12, 2), (15, 1), (19, 5)]


def joss():
    foot = 27
    paint = Paint(26, foot + 3)
    top = altar(paint, 1, 22, foot, seed=2) - len(POT)
    sticks(paint, (10, top), [(x + 1, y + 1) for x, y in TIPS], 1.5)
    for row, (left, right) in enumerate(POT):
        for x in range(left, right):
            across = (x + 0.5 - left) / (right - left)
            step = across * 4.2 + (row - 3) * 0.3 - (0.9 if row in (0, 2) else 0) + (1.2 if row == 1 else 0)
            paint.put(x + 1, top + row, CLAY[int(np.clip(step, 0, 5))])

    # the sand the sticks stand in, heaped over the rim, and a band pressed into the clay
    for x in range(8, 15):
        paint.put(x, top - 1, SAND[0 if x < 11 else 1])

    for x in range(7, 15):
        paint.put(x, top, SAND[1 if x < 12 else 2])

    for x in range(5, 17, 3):
        paint.put(x, top + 4, CLAY[3])
        paint.put(x + 1, top + 4, CLAY[1])

    for x in range(4, 18):
        paint.over(x, top + len(POT), (54, 74, 86), 0.45)

    return paint.values


def offering():
    foot = 26
    paint = Paint(32, foot + 3)
    top = altar(paint, 1, 28, foot, tall=7, seed=3, warm=True)
    sticks(paint, (21, 12), [(18, 4), (21, 2), (24, 3), (27, 7)], 1.3)
    # a banana leaf under it all, over the dish's rim
    for x in range(4, 27):
        paint.put(x, 16, LEAF[0 if x < 12 else 1])
        if x % 5 in (1, 2):
            paint.put(x, 17, LEAF[1 if x < 15 else 2])

    ball(paint, (17, 8, 9, 9), COCONUT)
    for x, y in ((20, 8), (21, 8), (21, 7)):
        paint.put(x, y, BANANA[2])

    ball(paint, (5, 10, 8, 6), MANGO)
    ball(paint, (11, 11, 7, 5), MANGO, tilt=0.15)
    ball(paint, (9, 6, 7, 6), MANGO, tilt=-0.1)
    paint.put(12, 6, LEAF[2])
    paint.put(13, 5, LEAF[1])
    for x, y, tone in ((24, 14, 0), (25, 13, 0), (26, 12, 1), (25, 15, 1), (26, 14, 1), (27, 13, 2), (26, 16, 2), (27, 15, 2)):
        paint.put(x, y, BANANA[tone])

    # the dish on its low turned foot
    for row, (left, right) in enumerate(((5, 26), (7, 24), (11, 20))):
        for x in range(left, right):
            if row or x % 5 not in (1, 2):
                paint.put(x, 17 + row, DISH[min(3, int((x - left) / (right - left) * 2.6 + (row == 1) * 0.8))])

    for x in range(8, 25):
        paint.over(x, top, (54, 74, 86), 0.45)

    return paint.values


# the shared stone hung with marigolds, without the shade and the scraps at its own foot
HUNG = GAME / 'backdrops/sambor-prei-kuk/dress/of-garland-stone.png'


def garlanded():
    stone = Image.open(HUNG).convert('RGBA')
    stone = stone.crop((0, 0, stone.width, stone.height - 5))
    foot = stone.height + 5
    paint = Paint(stone.width + 6, foot + 3)
    top = altar(paint, 1, stone.width + 2, foot, tall=7, seed=6)
    values = np.asarray(stone)
    for y, x in zip(*np.nonzero(values[..., 3] > 200)):
        paint.put(int(x) + 2, int(y), values[y, x, :3])

    for x in range(4, stone.width + 2):
        if values[-1, min(stone.width - 1, max(0, x - 2)), 3]:
            paint.over(x, top, (54, 74, 86), 0.45)

    return paint.values
