"""What is broken through the Cave's far wall (`pd_zone_cave_hall.py`): the window onto the far gallery, with
the shaft of rock left standing in it, and the passage that goes off into the dark behind the sump."""
import numpy as np

from pd_kit_drips import spikes
from pd_kit_matter import noise, paint, ramp

WIDTH, HEIGHT = 640, 216
WALL = ramp('#18203c', '#202d50', '#2a3c62', '#385074', '#4b6786', '#637f96', '#8098a5', '#a0b1b5')
# the window's rim as (column, its head's row, its sill's); its foot stands in the far lake
WINDOW = [(320, 152, 158), (324, 130, 174), (331, 118, 186), (337, 96, 188), (345, 90, 194), (352, 73, 196), (360, 76, 196), (369, 62, 192),
          (380, 50, 190), (391, 53, 196), (399, 66, 198), (411, 64, 198), (421, 80, 192), (428, 84, 188), (434, 104, 190), (443, 110, 186),
          (449, 130, 178), (455, 150, 160)]
# the rock left standing in it: its middle, by row, and half its width
SHAFT = [(50, 366, 13), (74, 364, 8), (96, 361, 4.5), (118, 360, 4), (140, 361, 5), (164, 363, 8), (186, 365, 13), (200, 366, 17)]
PASSAGE = [(200, 172, 180), (203, 146, 188), (207, 124, 190), (211, 98, 191), (215, 84, 192), (219, 92, 192), (224, 112, 192), (230, 128, 190),
           (236, 136, 188), (241, 152, 182), (243, 166, 174)]


def hole(rim, seed, by=3.0):
    """The columns of an opening and, for each, its head's row and its sill's, broken as rock breaks."""
    columns = np.arange(rim[0][0], rim[-1][0] + 1)
    heads, sills = (np.interp(columns, [each[0] for each in rim], [each[part] for each in rim]) for part in (1, 2))
    rough = noise((len(columns) + 8, 8), (6, 8), seed)[0][:len(columns)] * by + noise((len(columns) + 8, 8), (3, 8), seed + 1)[0][:len(columns)] * by * 0.6

    return columns, np.round(heads + rough).astype(int), np.round(sills - rough * 0.6).astype(int)


def rimmed(pixels, tones, rim, seed, teeth=0.42):
    """The wall round an opening: thicker and darker over it, lit on its right jamb and its sill, teeth
    hung from its head. Gives back what is open."""
    columns, heads, sills = hole(rim, seed)
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    open_ = np.zeros((HEIGHT, WIDTH), bool)
    for column, head, sill in zip(columns, heads, sills):
        open_[head:sill, column] = True
    near = np.full(open_.shape, 9)
    for far in range(8, 0, -1):
        grown = open_.copy()
        for axis in (0, 1):
            for step in (-far, far):
                grown |= np.roll(open_, step, axis)
        near[grown & ~open_] = far
    middle = columns.mean()
    side = np.where(x > middle, 1.1, -0.9) * np.clip(np.abs(x - middle) / (len(columns) / 2), 0, 1) + np.where(y > 150, 0.8, -0.35)
    ring = (near < 8) & ~open_
    change = np.where(near == 1, side * 1.4 + 0.2, side * (1 - near / 9))
    pixels[ring] = paint(np.clip(tones + change, 0, 7), WALL).astype(float)[ring]
    strip, _ = spikes((128, 32), seed + 2)
    skip = round(31 * (1 - teeth))
    drips = paint(np.where(np.isnan(strip), np.nan, strip * 0.5 + 0.9), WALL)[skip:]
    for column, head in zip(columns, heads):
        for row in np.flatnonzero(drips[:, column % 128, 3]):
            if head + row - 1 < HEIGHT:
                pixels[head + row - 1, column] = drips[row, column % 128]
                open_[head + row - 1, column] = False

    return open_


def standing(pixels, tones, open_):
    """The waisted shaft of rock that parts the window in two, lit on its right by what lies behind it."""
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    rows, middles, halves = zip(*SHAFT)
    rough, bites = (noise((HEIGHT, 8), (span, 8), seed)[0][:, None] for span, seed in ((11, 395), (4, 396)))
    across = (x - np.interp(y, rows, middles) - rough * 2.6) / np.clip(np.interp(y, rows, halves) + bites * 2.2, 2.4, None)
    there = (np.abs(across) < 1) & open_
    turned = tones * 0.6 + 0.7 + across * 0.7 + (across > 0.72) * 1.5 - (across < -0.8) * 0.8
    pixels[there] = paint(np.clip(turned, 0, 6), WALL).astype(float)[there]

    return there


def dark_way(pixels, open_):
    """The passage goes in under one arch behind another, each a tone nearer to the dark, a thread of
    water shining on its floor."""
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    for tone, middle, half, head in ((1.7, 218, 15, 96), (1.0, 221, 11, 116), (0.4, 224, 7, 136)):
        off = np.abs(x - middle - noise((HEIGHT, 8), (13, 8), 353 + half)[0][:, None] * 3.4 - noise((HEIGHT, 8), (4, 8), 354 + half)[0][:, None] * 1.6)
        inside = open_ & (off < half) & (y > head + (off / half) ** 2.2 * 16)
        grain = noise((WIDTH, HEIGHT), (7, 5), 351) * 0.45
        pixels[open_ & inside] = paint(np.clip(tone + grain, 0, 3), WALL).astype(float)[open_ & inside]
        rim = inside & ~np.roll(inside, 1, 0)
        pixels[rim] = (*WALL[0], 255)
    for row, left, right, tone in ((176, 214, 238, 4), (179, 206, 226, 5), (179, 231, 239, 3), (182, 210, 241, 4), (186, 203, 222, 5)):
        there = open_[row, left:right] & (np.arange(left, right) % 9 > 1)
        pixels[row, left:right][there] = (*WALL[tone], 255)

    return pixels
