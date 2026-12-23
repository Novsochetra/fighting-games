"""Three stones of the roof let down off its ridge and tied to be carried: a plain one with a moulded lip, one
with a row of lotus petals, and one that broke on the way."""
import numpy as np

from bm_props_matter import blank, lay, put
from bm_props_parts import knot, roped
from bm_props_shapes import grain, lined
from bm_props_wood import log
from bm_props_worn import bitten, chipped, shouldered, stained, sunlit

PETAL = ('..hh..', '.hhoo.', 'hhooom', 'hhooom', 'hhoomm', 'hooomm', '.oomm.')
PETAL_TONES = dict(h=0.16, o=0.04, m=-0.08)


def face(wide, tall, seed, rough=0.07):
    """A dressed face in low sun: warm for two thirds of it, and only its last third turned to the blue."""
    x = np.linspace(0, 1, wide)[None]
    y = np.linspace(0, 1, tall)[:, None]
    light = np.interp(x, (0, 0.3, 0.6, 0.72, 0.9, 1), (0.72, 0.66, 0.58, 0.46, 0.3, 0.24)) - y * 0.08

    return light + grain(wide, tall, (6, 3), seed, rough)


def plain(wide):
    """A lip over a hollow, and under them nothing but the stone."""
    light = face(wide, 14, 31)
    light[1:4] += np.array([0.3, 0.16, 0.04])[:, None]
    light[4] -= 0.2
    light[-2] -= 0.16

    # one crack from its lip out through its foot: a short one in its middle was read as a letter
    for row, x in enumerate((17, 17, 18, 20, 21, 21, 22, 24, 25, 25, 24, 25, 27, 28)):
        light[row, x], light[row, x + 1] = 0.06, min(1, light[row, x + 1] + 0.14)

    return put(blank(wide, 14), lined(np.clip(light, 0.06, 1), 1), 'odd_stone')


def petalled(wide, count=5):
    """Broad petals side by side: what lies between them is brown in the sun and blue out of it."""
    light = face(wide, 13, 33, 0.04)
    ground = np.where(light > 0.5, 0.43, 0.14)
    ground[-1] = 0.14
    carved = np.vstack([light[:3] + np.array([0.28, 0.12, -0.04])[:, None], ground[3:11], light[11:]])
    each = len(PETAL[0]) + 1
    left = (wide - count * each + 1) // 2
    for i in range(count):
        for y, row in enumerate(PETAL):
            for x, letter in enumerate(row):
                if letter in PETAL_TONES:
                    column = left + i * each + x
                    carved[y + 4, column] = light[y + 4, column] + PETAL_TONES[letter]

    return put(blank(wide, 13), lined(np.clip(carved, 0.14, 1), 1), 'stone')


def broken(wide):
    """Its upper half gone: raw stone in slanted planes, the sun on the ones that look up."""
    light = face(wide, 15, 35, 0.05)
    y, x = np.mgrid[0:15, 0:wide]
    planes = ((x * 0.55 + y) // 4.2 + (x // 9)) % 3
    light = light + np.choose(planes.astype(int), (0.12, -0.03, -0.13)) * (y < 10)
    out = put(blank(wide, 15), lined(np.clip(light, 0.16, 1), 1), 'stone')
    line = np.interp(np.arange(wide), (0, 4, 7, 12, 16, 20, 24, wide - 1), (4, 3, 1, 1, 3, 2, 6, 8))

    return bitten(out, y < line[None])


def roof_stones():
    out = blank(38, 41)
    lay(out, broken(29), 5, 0)
    lay(out, chipped(petalled(36), (0, 12, 3), seed=3), 0, 14)
    lay(out, chipped(plain(37), (36, 13, 4), seed=4), 1, 27)
    for i, y in enumerate((12, 25)):
        put(out, log((31, 34)[i], 4, 71 + i, base=0.5), 'new_timber', (4, 2)[i], y)

    stained(out, 27, 18, 9, 4, 2)
    # between two petals, so none of them is lost
    for x in (7, 28):
        roped(out, x, 2 + (x > 20) * 6, 40)
        knot(out, x - 1, 10 + (x > 20) * 13)

    return shouldered(sunlit(out, 3), 15, 8, 5, deep=2, tufts=False)
