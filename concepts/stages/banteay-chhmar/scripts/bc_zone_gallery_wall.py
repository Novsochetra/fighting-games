"""The carved wall again with a finished place in each opening under it (`gallery-carved`): the
moat's way in, lamp niches, the crypt of the fallen bay with its shaft of light, the raiders' store,
the vigil under the many-armed panel; past its broken end it is cut away, so the yard shows.
"""
import numpy as np
from PIL import Image

from bc_art import LAYERS, save
from bc_fit import folded
from bc_zone_gallery_shrine import gold, shrine
from bc_zone_gallery_under import (BEFORE, FOOT, Under, balusters, culvert, lit, mouth, niche,
                                   shaded, shaft_of_day)

AMBER, DAY, SHIMMER = (232, 158, 76), (226, 220, 186), (96, 140, 132)
WIDTH = 1856
# the broken courses at the wall's end, each step a course lower
END = ((1302, 160), (1310, 168), (1322, 176), (1330, 186), (1342, 194))


def water_gate(base, stone, day):
    base.courses(-134, 0, 164, 216, 2)
    culvert(stone, day, -62)
    balusters(stone, -110, 3, 173, 188)


def drains(base, stone, glow):
    base.courses(76, 148, 164, 216, 2)
    niche(stone, glow, 112, 168)
    base.courses(156, 276, 164, 216, 2)
    balusters(stone, 176, 3, 173, 188)
    niche(stone, glow, 218, 168)
    balusters(stone, 240, 3, 173, 188)


def crypt(base, stone, dark):
    """Two pillars and the corbel arch between them, a stepped stand on a sill just over the water."""
    base.courses(336, 460, 122, 216, 1)
    for step in range(9):
        half = 34 - step * step // 3
        stone.rect(392 - half - 5, 150 - step * 2, 392 - half, 151 - step * 2, 3)
        stone.rect(392 + half, 150 - step * 2, 392 + half + 5, 151 - step * 2, 2)
        dark.rect(392 - half + 1, 150 - step * 2, 392 + half - 1, 151 - step * 2, 0)

    dark.rect(359, 152, 425, 183, 0)
    dark.courses(360, 425, 162, 184, 0)
    for x in (348, 424):
        stone.rect(x, 150, x + 12, 183, 2)
        stone.rect(x, 150, x + 1, 183, 4)
        stone.rect(x + 12, 150, x + 12, 183, 1)
        for y, out in ((148, 3), (152, 1), (179, 2), (182, 3)):
            stone.rect(x - out, y, x + 12 + out, y + 2, 3)
            stone.rect(x - out, y, x + 12 + out, y, 4)

    stone.rect(330, 184, 456, 190, 2)
    stone.rect(330, 184, 456, 184, 5)
    stone.rect(330, 187, 456, 187, 1)


def store(base, dark):
    """Under the raiders' stage: plain walling and a low bricked mouth they have broken open."""
    base.courses(536, 700, 164, 216, 2)
    mouth(dark, 652, 21, 174, 0)
    mouth(dark, 562, 12, 176, 1)


def vigil(base, stone, dark):
    """Three places under the panel, the middle one widest, each with its sill for lights."""
    base.courses(920, 1128, 164, 216, 2)
    for middle, half in ((952, 20), (1024, 29), (1096, 20)):
        mouth(dark, middle, half, 168, 1)
        stone.rect(middle - half, 184, middle + half, 192, 2)
        stone.rect(middle - half, 184, middle + half, 184, 5)

    for row, half in enumerate((3, 6, 8, 9, 10, 10, 10, 9, 8, 6, 3)):
        stone.rect(1024 - half, 173 + row, 1024 + half, 173 + row, 2)
        if row in (2, 3, 7, 8):
            for x in range(1024 - half + 1, 1024 + half, 4):
                stone.rect(x, 173 + row, x + 1, 173 + row, 4)

    stone.rect(1022, 176, 1026, 180, 4)
    stone.rect(1023, 177, 1025, 179, 2)


def rooms(values):
    base, dark = Under(WIDTH, 'crypt', 7), Under(WIDTH, 'crypt', 11)
    stone, glow, day = Under(WIDTH, 'crypt', 3), Under(WIDTH, 'glow', 4), Under(WIDTH, 'day', 5)
    water_gate(base, stone, day)
    drains(base, stone, glow)
    crypt(base, stone, dark)
    store(base, dark)
    vigil(base, stone, dark)
    out = Image.fromarray(values)
    for brush in (base, dark, stone, glow, day):
        out.alpha_composite(brush.image)

    return np.asarray(out).copy()


def lights(values):
    shaft_of_day(values, (128, 346, 358), (184, 380, 408), DAY)
    # the moat's shimmer in the raiders' store
    lit(values, (652, 184), (30, 13), SHIMMER, (0.42, 0.26, 0.12))
    for spot, reach in (((112, 179), (30, 18)), ((218, 179), (30, 18)),
                        ((368, 178), (18, 14)), ((420, 178), (18, 14)), ((952, 180), (30, 18)),
                        ((1024, 180), (44, 22)), ((1096, 180), (30, 18))):
        lit(values, spot, reach, AMBER)

    return values


def broken_end(values):
    """Course by course the wall's foot stops, each course a little further out than the one over it."""
    rows = [row for _, row in END] + [FOOT]
    for (offset, row), last in zip(END, rows[1:]):
        values[row:last, offset + BEFORE:] = 0
        values[row:last, offset + BEFORE - 1, :3] = (16, 25, 37)

    values[150:END[0][1], END[0][0] + BEFORE:] = 0

    return values


def carved():
    values = shaded(np.asarray(Image.open(LAYERS / 'gallery-wall.png').convert('RGBA')).copy())
    whole = Image.fromarray(broken_end(lights(rooms(values))))
    whole.alpha_composite(shrine(WIDTH))
    under = folded(whole.crop((0, 124, WIDTH, FOOT)), 48)
    solid = np.asarray(whole).copy()
    painted = np.asarray(under)
    changed = (np.asarray(Image.open(LAYERS / 'gallery-wall.png').convert('RGBA'))[124:] != solid[124:]).any(axis=2)
    solid[124:][changed] = painted[changed]
    # last, or the few colours of the stone would swallow it
    finished = Image.fromarray(solid)
    finished.alpha_composite(gold(WIDTH))

    return finished


if __name__ == '__main__':
    save(carved(), 'gallery-carved.png')
