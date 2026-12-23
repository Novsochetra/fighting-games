"""The shade of the great tree on the bank, painted into the road, and the sun that comes through its leaves
(`fx/moat-dapple-0..5`): small flat pools of it on the turf and the laterite, that go to and fro with the crown."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise

FRAMES = 6
# from where to where along the road's picture the tree's shade lies, both on ragged lines; the light is laid on
# these rows
START, EDGE, TOP, FOOT = 74, 252, 184, 206
SUN, HEART = (50, 44, 12), (88, 76, 28)


def under_tree(sheet):
    """One clean tone of shade over the bank, open where the sun lies through a gap all morning."""
    height, width = sheet.tone.shape
    x = np.arange(width)
    ragged = noise((width, 8), (17, 8), 61)[0] * 9
    gaps = noise((width, 64), (13, 5), 63)
    for row in range(150, height):
        at = x + (row - TOP) * 0.5
        shaded = (at < EDGE + ragged) & (at > START + ragged) & (gaps[row % 64] < 0.42)
        sheet.tone[row, shaded] -= 0.8


def spots():
    random = np.random.default_rng(12)
    x = START + 8.0
    while x < EDGE - 6:
        for row in (random.integers(0, 4), random.integers(6, 18)):
            if random.random() < 0.85:
                yield x + random.uniform(-3, 3), row, random.uniform(2.6, 6), random.uniform(0.9, 2), random.uniform(0, 1)

        x += random.uniform(6, 13)


def dapple(frame):
    """Its first column is `START` along the road's picture."""
    wide = EDGE + 6 - START
    out = np.zeros((FOOT - TOP, wide, 4), np.uint8)
    y, x = np.mgrid[0:FOOT - TOP, START:START + wide]
    for middle, row, across, down, beat in spots():
        turn = 2 * np.pi * (frame / FRAMES + beat * 0.4)
        at, reach = middle + np.sin(turn) * 1.8, across * (1 + 0.22 * np.cos(turn))
        far = np.hypot((x - at) / reach, (y - row - (x - at) * 0.12) / down)
        out[far < 1] = (*SUN, 255)
        out[far < 0.5] = (*HEART, 255)

    return Image.fromarray(out)
