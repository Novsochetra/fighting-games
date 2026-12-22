"""The village's hooded lanterns: a palm-leaf hat over the glass, so the rain never reaches the flame.
One to hang by its cord, one on a bracket off a post, one at the tip of a bent bamboo; and the poor man's
light, a wick in half a coconut on three strings."""
import numpy as np

from pd_zone_village_matter import CANE, FIRE, INK, STRAW, blank, box, lashing, lay, letters
from pd_zone_village_water import TIMBER

HOOD = [
    '......c......',
    '.....kck.....',
    '....kssmk....',
    '...kslsmdk...',
    '..kslsmsmdk..',
    '.kslsmsmsddk.',
    'kslsmsmsmsddk',
    '.kkkkkkkkkkk.',
    '...kgfffgk...',
    '...kfhwhfk...',
    '...kfhwhfk...',
    '...kfhhhfk...',
    '...kgfhfgk...',
    '...kkkkkkk...',
    '....kbbbk....',
    '.....kkk.....',
]
HOOD_INKS = {'k': INK, 'c': CANE[2], 'l': STRAW[8], 's': STRAW[6], 'm': STRAW[4], 'd': STRAW[2], 'g': FIRE[1],
             'f': FIRE[3], 'h': FIRE[4], 'w': FIRE[5], 'b': (72, 62, 58)}


def lantern():
    return letters(HOOD, HOOD_INKS)


def hung(cord=9):
    """On its cord: the flame at (6, cord + 10)."""
    canvas = blank(13, cord + 16)
    for y in range(cord):
        canvas[y, 6] = (*CANE[3 if y % 3 else 1], 255)

    return lay(canvas, lantern(), 0, cord)


BOWL = [
    '......c......',
    '.....c.c.....',
    '.....c.c.....',
    '....c...c....',
    '....c.f.c....',
    '...c..f..c...',
    '...c.fhf.c...',
    '..c..hwh..c..',
    '.kk.fhwhf.kk.',
    '.klgghhhggsk.',
    '..kddddddmk..',
    '..kmddddmmk..',
    '...kmmmmmk...',
    '....kkkkk....',
]
BOWL_INKS = {'k': INK, 'c': CANE[1], 'g': FIRE[2], 'f': FIRE[3], 'h': FIRE[4], 'w': FIRE[5], 'l': (150, 92, 58),
             's': (96, 60, 46), 'd': (72, 46, 40), 'm': (46, 32, 36)}


def bowl(cord=12):
    """On its strings: the flame at (6, cord + 6)."""
    canvas = blank(13, cord + 14)
    for y in range(cord):
        canvas[y, 6] = (*CANE[3 if y % 3 else 1], 255)

    return lay(canvas, letters(BOWL, BOWL_INKS), 0, cord)


def bracket():
    """Off a post to its left: an arm, its brace, the lantern on a short cord, the flame at (6, 18)."""
    canvas = blank(20, 26)
    for row, colour in enumerate((INK, TIMBER[5], TIMBER[3], INK)):
        box(canvas, 3, row, 20, row + 1, colour)
    for i in range(7):
        box(canvas, 11 + i, 9 - i, 13 + i, 11 - i, TIMBER[3])
        canvas[11 - i, 11 + i] = (*INK, 255)
    box(canvas, 6, 4, 7, 8, CANE[2])

    return lay(canvas, lantern(), 0, 8)


def rod(height=82):
    """A long bamboo lashed to a stake, bent over by the lantern at its tip: the flame at (31, 31)."""
    canvas = blank(38, height)
    for i in range(200):
        share = i / 199
        x = 5 + 26 * share ** 2.6
        y = height - 3 - (height - 7) * np.sin(share * np.pi / 2) ** 0.92 + 5 * max(0, share - 0.82) / 0.18
        thick = 3 if share < 0.45 else 2
        ring = round(share * 160) % 15 == 0
        for across in range(thick):
            level = (4, 3, 1)[across] - (2 if ring else 0)
            canvas[round(y), round(x) + across] = (*CANE[max(0, level)], 255)
        for side in (-1, thick):
            if canvas[round(y), round(x) + side, 3] == 0:
                canvas[round(y), round(x) + side] = (*INK, 255)
    for i, level in enumerate((5, 4, 3, 1)):
        box(canvas, 8 + i, height - 24, 9 + i, height - 2, TIMBER[level])
    box(canvas, 12, height - 24, 13, height - 2, INK)
    box(canvas, 8, height - 25, 12, height - 24, INK)
    lashing(canvas, 4, height - 20, 8, 4)
    lashing(canvas, 4, height - 10, 8, 3)
    box(canvas, 31, 9, 32, 21, CANE[2])
    canvas[height - 2, 2:16] = (12, 16, 20, 150)
    canvas[height - 1, 4:14] = (12, 16, 20, 90)

    return lay(canvas, lantern(), 25, 20)


AMBER = [(255, 214, 142), (226, 158, 92), (150, 98, 60)]
RUN = 44
# each drop's column at the flame's height, how far down its run it starts, how long it is
DROPS = ((-17, 5, 6), (-11, 27, 7), (-6, 12, 6), (-1, 36, 8), (4, 20, 7), (9, 2, 6), (14, 31, 7), (19, 15, 5))


def lit_rain(frame, size=48):
    """The storm's rain where it falls past a lamp, which hangs in the middle of the picture: short streaks on
    the rain's own slant, straw by the flame, going out toward the halo's edge."""
    canvas = blank(size, size)
    middle = size // 2
    for column, start, long in DROPS:
        foot = (start + frame * RUN // 4) % RUN
        for step in range(long):
            down = foot - step - RUN // 2
            x, y = middle + column + round(down * 0.36), middle + down
            away = np.hypot(x - middle, y - middle)
            if away < 20 and away > 5:
                canvas[y, x] = (*AMBER[0 if away < 10 else 1 if away < 15 else 2], 255 - step * 26)

    return canvas


LAMPS = {'lantern-hung': hung, 'lantern-bracket': bracket, 'lantern-rod': rod, 'lamp-bowl': bowl,
         **{f'lamp-rain-{i}': (lambda frame=i: lit_rain(frame)) for i in range(4)}}
