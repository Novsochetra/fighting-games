"""Where the hoist's ride ends: the raiders' head frame over the hole in the terrace, its posts set in
the paving either side, a wheel under its beam and a grey tarp thrown over one shoulder of it."""
import numpy as np
from PIL import Image

from pd_art import painting, trimmed
from pd_kit_wood import log
from pd_rides_hoist import clean
from pd_rides_rope import HEMP, TIMBER, coloured, guide, on

WIDE, TALL, POST = 182, 140, 76


def wheel():
    """The hoist's second painting has the wheel face-on, with its axle and its two turns of rope."""
    body = np.asarray(clean(trimmed(painting('hoist-r2b', None, 24))))

    return body[0:21, 47:67]


def brace(canvas, foot, head, wide=6):
    """A slanted strut between two spots, lit along its upper side."""
    (x0, y0), (x1, y1) = foot, head
    steps = abs(y1 - y0)
    for i in range(steps + 1):
        x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
        for step in range(wide):
            tone = (0, 5, 4, 3, 2, 0)[step]
            canvas[y, x + step] = (*TIMBER[tone].astype(int), 255)

    return canvas


def lashed(canvas, left, top, wide=16, tall=13):
    """The raiders' rope cross over a joint."""
    for i in range(tall):
        for x in (round(i * (wide - 3) / (tall - 1)), round((tall - 1 - i) * (wide - 3) / (tall - 1))):
            canvas[top + i, left + x : left + x + 3] = [(*HEMP[tone].astype(int), 255) for tone in (3, 4, 1)]

    return canvas


def head():
    canvas = np.zeros((TALL, WIDE, 4), np.uint8)
    middle = WIDE // 2
    for side, seed in ((-1, 5), (1, 8)):
        upright = guide(192, 9, seed, 3.2)[20 : 20 + TALL - 6]
        on(canvas, upright, middle + side * POST - 6, 6)
        brace(canvas, (middle + side * (POST - 30) - 3, 18), (middle + side * (POST - 5) - 3, 44))
    tones = log(WIDE - 6, 10, 4, 3.6)
    tones[-1] = tones[:, 0] = tones[:, -1] = 0.3
    on(canvas, coloured(tones, TIMBER), 3, 10)
    for side in (-1, 1):
        lashed(canvas, middle + side * POST - 8, 8)
    disc = wheel()
    on(canvas, disc, middle - disc.shape[1] // 2, 15)

    return canvas


def pictures():
    return {'ride/hoist-head': Image.fromarray(head())}
