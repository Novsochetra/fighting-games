"""The village's small made things: a winnowing tray against a post, a cast net hung to dry, the
bamboo raft from its side, the spirit house's own pile, a mooring ring."""
import numpy as np

from pd_zone_village_matter import CANE, INK, blank, box, cane, inked
from pd_zone_village_water import TIMBER, WEED, stilt

WEAVE = [(70, 54, 40), (104, 82, 56), (140, 114, 76), (176, 150, 102), (204, 182, 132)]
CORD = [(64, 60, 52), (104, 98, 82), (146, 138, 112), (184, 176, 146)]
WET = (196, 208, 210)


def tray(size=21):
    """A round winnowing tray stood on its rim: a bamboo hoop round a diagonal weave, lit from the
    left, darker toward its foot."""
    canvas = blank(size, size)
    middle = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            away = np.hypot(x - middle, y - middle)
            if away > middle + 0.3:
                continue
            if away > middle - 1.6:
                level = 4 if (x - middle) + (y - middle) < -3 else 2 if x < middle else 1
                canvas[y, x] = (*CANE[level], 255)
                continue
            twill = (x + y) // 2 % 2 == 0 if (x // 4 + y // 4) % 2 else (x - y) // 2 % 2 == 0
            lit = 3 - (x + y > size) - (y > size * 0.7)
            canvas[y, x] = (*WEAVE[max(0, lit - (0 if twill else 1))], 255)

    return inked(canvas)


def cast_net(height=30):
    """A cast net hung by its line from a peg: narrow at the top, its hem of weights wide and dark."""
    canvas = blank(19, height)
    box(canvas, 8, 0, 11, 2, TIMBER[4])
    for y in range(2, height - 2):
        share = (y - 2) / (height - 5)
        half = 1 + round(7.6 * share ** 0.8)
        for x in range(9 - half, 10 + half):
            if (x + y) % 3 == 0 or (x - y) % 3 == 0:
                canvas[y, x] = (*CORD[2 if x < 9 else 1], 255)
        canvas[y, 9 - half] = (*CORD[3], 255)
        canvas[y, 9 + half] = (*CORD[0], 255)
    for x in range(1, 18):
        canvas[height - 2, x] = (*CORD[1], 255)
        if x % 2:
            canvas[height - 1, x] = (*TIMBER[1], 255)

    return canvas


def raft(width=48):
    """Long poles lashed side by side, seen from the side: the near one whole with its nodes, the
    far ones showing over it, two lashings, wet light on its top."""
    canvas = blank(width, 11)
    for top, start, thick in ((0, 6, 3), (2, 0, 4), (6, 2, 4)):
        cane(canvas, start, top, width - (6 - start), top + thick, min(thick, 4), 12, start + top)
        box(canvas, start, top + thick - 1, width - (6 - start), top + thick, CANE[0])
    for x in (9, width - 13):
        for row in range(1, 10):
            box(canvas, x, row, x + 3, row + 1, CANE[4 if row % 2 else 2])
            canvas[row, x + 3] = (*CANE[1], 255)
    for x in range(2, width - 8):
        if x // 5 % 3:
            canvas[2, x] = (*WET, 255)

    return inked(canvas, 'lrb')


def spirit_pile(height=124):
    """The tall carved pile a spirit house stands on, its cap a little wider than the house's foot."""
    canvas = blank(16, height)
    stilt(canvas, 5, 6, height, 6, height - 40)
    box(canvas, 1, 0, 15, 4, TIMBER[5])
    box(canvas, 1, 3, 15, 4, TIMBER[2])
    box(canvas, 3, 4, 13, 6, TIMBER[3])
    box(canvas, 0, 0, 1, 4, INK)
    box(canvas, 15, 0, 16, 4, INK)
    box(canvas, 1, 4, 3, 5, INK)
    box(canvas, 13, 4, 15, 5, INK)
    for row in (14, 20):
        box(canvas, 5, row, 11, row + 2, CANE[3])
        box(canvas, 5, row + 1, 11, row + 2, CANE[1])

    return canvas


def mooring(height=30):
    """An iron ring on a post's face, its rope hanging down into the water, weed at the tide line."""
    canvas = blank(12, height)
    for y, x in ((0, 4), (0, 5), (0, 6), (1, 3), (1, 7), (2, 3), (2, 7), (3, 4), (3, 5), (3, 6)):
        canvas[y, x] = (*TIMBER[0], 255)
    canvas[1, 4] = (*TIMBER[4], 255)
    for y in range(3, height - 6):
        x = 6 + round(1.4 * np.sin(y / 4))
        canvas[y, x] = (*CANE[3 if y % 3 else 1], 255)
        canvas[y, x + 1] = (*CANE[0], 255)
    for x in range(1, 11):
        for y in range(height - 6, height - 6 + 2 + (x * 7) % 5):
            canvas[min(y, height - 1), x] = (*WEED[(x + y) % 3], 255)

    return canvas
