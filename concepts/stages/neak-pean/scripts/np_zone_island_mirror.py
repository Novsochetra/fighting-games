"""The sanctuary turned over in the lake before it, into `dress/is-mirror-*.png`: its own painted picture
upside down and pressed flat, in level strokes of one colour each, long under its stair and short at its sides,
whole at its foot and ever fewer below, so the lake's own painted waves show between them. It is the temple's own
picture, so build that first; the offsets this prints are neak-pean-air-island-life.js's.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_mirror.py
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS
from np_zone_island_kit import TALL, picture_of, values_of
from np_zone_island_life import PAD, overlay

# the plinth's foot, and the row its picture ends on: the kerb and the shallow water begin there
FOOT, LAST = 130, 155
# columns of the screen, from the horse's plinth to well behind the gate's steps
OPEN = (130, 352)
# so many rows of the temple to a row of the lake: it is seen from a little over the water
FLAT = 3.4
# the sun on the stone it shows, and how much of the lake it takes near the plinth and at its end
SUN, STRENGTH = (1.2, 1.06, 0.8), (150, 46)
SWING = ((0, 1, 2, 1), (1, 0, -1, 0), (2, 1, 0, 1), (-1, 0, 1, 0))
# how long a stroke is under the stair and at the sides, and how much of a row is stroke, from the foot down
LONG, SHORT, STAIR = (7, 15), (3, 8), (206, 266)
KEPT = ((1, 3, 6, 10, 16, 25), (1, 0.85, 0.62, 0.4, 0.26, 0.12))


def strokes(row, down):
    """A row of the picture in strokes of their own middle's colour; what is left out is clear."""
    rng = np.random.default_rng(500 + down)
    out = np.zeros(row.shape)
    x = PAD + OPEN[0] + int(rng.integers(6))
    while x < PAD + OPEN[1]:
        under = STAIR[0] <= x - PAD < STAIR[1]
        long = int(rng.integers(*(LONG if under else SHORT)))
        middle = row[min(x + long // 2, len(row) - 1)]
        if middle[3] and rng.random() < np.interp(down, *KEPT) + 0.12 * under:
            out[x:x + long] = middle

        x += long

    return out


def mirror(temple):
    values = values_of(temple)
    values[..., :3] *= SUN
    frames = [np.zeros(values.shape) for _ in range(4)]
    for row in range(FOOT + 1, LAST + 1):
        down = row - FOOT
        shown = strokes(values[int(FOOT - 2 - down * FLAT)], down)
        shown[:, 3] = (shown[:, 3] > 0) * np.interp(down, (1, LAST - FOOT), STRENGTH)
        for beat, frame in enumerate(frames):
            frame[row] = np.roll(shown, SWING[down % 4][beat] * (1 + down // 9), axis=0)

    return [picture_of(frame) for frame in frames]


if __name__ == '__main__':
    overlay('is-mirror', mirror(Image.open(BACKDROPS / 'island-temple.png').convert('RGBA').crop((0, 0, 416, TALL))))
