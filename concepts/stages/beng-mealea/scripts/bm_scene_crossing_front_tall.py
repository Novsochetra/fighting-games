"""What stands up out of the near water before the fight, cut off by the foot of the screen: an old lotus leaf
gone brown along its edge and curled up, a bud that is still shut with a dragonfly on it, and two things nearer
still, a clump of reeds that is dark against the moat and a lotus leaf on its stalk with the sun on it. None is taller than the
bamboo under the raft, so no fighter ever stands behind one."""
import numpy as np
from PIL import Image

from bm_inks import LOTUS
from bm_scene_crossing_parts import RAMPS, WATERS, clear

# how tall their pictures are: their foot is the foot of the screen
TALL = 26
LEAF, DEAD = RAMPS['leaf'], RAMPS['dead']


def dot(pixels, x, row, ink):
    if 0 <= row < pixels.shape[0] and 0 <= x < pixels.shape[1]:
        pixels[row, x] = (*np.asarray(ink).astype(np.uint8), 255)


def stalk(pixels, foot, top, bow, inks=(1, 2)):
    """From below the screen up to `top`, (column, row): its left side the lighter."""
    for row in range(top[1], TALL):
        share = (row - top[1]) / max(1, TALL - top[1])
        x = round(top[0] + (foot - top[0]) * share + bow * np.sin(share * np.pi))
        dot(pixels, x, row, LEAF[inks[1]])
        dot(pixels, x + 1, row, LEAF[inks[0]])


def curled(dip):
    """An old leaf lies flat with its far half rolled up over itself, a younger one half under it."""
    pixels = np.asarray(clear(66, TALL)).copy()
    y, x = np.mgrid[0:TALL, 0:66].astype(float)
    for middle, row, wide, tall, old in ((46, 19.6 - dip * 0.6, 15, 3.2, False), (22, 21.4 + dip * 0.6, 19, 3.8, True)):
        over, down = (x - middle) / wide, (y - row) / tall
        far = np.hypot(over, down)
        face = far <= 0.97
        under = ~face & np.pad(face, ((1, 0), (1, 0)))[:-1, :-1]
        pixels[under] = (*WATERS[0], 255)
        tone = np.where(over + down < -0.2, 3, np.where(over + down < 0.7, 2, 1))
        pixels[face, :3], pixels[face, 3] = LEAF[tone[face]], 255
        edge = face & (far > (0.78 if old else 0.86))
        ink = DEAD[np.where(over < 0.1, 2, 1)] if old else LEAF[np.where(over < 0.2, 4, 2)]
        pixels[edge, :3] = ink[edge]
        rib = face & (np.abs(down) * tall < 0.5) & (np.abs(over) < 0.66) & (np.abs(over) > 0.1)
        pixels[rib, :3] = LEAF[1]

    # its far edge has dried and come up: seen from under, brown, with one line of light along its back
    for i, up in enumerate((1, 2, 3, 4, 4, 5, 5, 5, 4, 4, 3, 3, 2, 1)):
        column, foot = 8 + i, 20 + dip - (i > 3) - (i > 9) * -1
        for step in range(up):
            dot(pixels, column, foot - step, DEAD[4 if step == up - 1 and 2 < i < 9 else 3 if step == up - 1 else 1 if step == 0 else 2])

    for column, row in ((30, 22), (31, 22), (27, 24), (15, 24), (16, 24)):
        dot(pixels, column, row + (dip if row < 24 else 0), DEAD[1])

    return Image.fromarray(pixels)


BUD = ('...p...', '..ppq..', '..pqq..', '.ppqqr.', '.pqqqr.', '.pqqrr.', '..qrr..', '...g...')
# the wings, the body and the eye of the dragonfly
FLY_INKS = [np.array(ink) for ink in ((222, 232, 196), (228, 156, 66), (92, 54, 36))]
FLY = (('.w.....w..', '..ww.ww...', 'e.bbbbbbbb', '..ww.ww...', '...w...w..'), ('..........', '.wwwwwww..', 'e.bbbbbbbb', '..wwwwww..', '..........'))


def shut_bud(beat):
    """The bud over a pair of leaves; the dragonfly lets its wings down and lifts them."""
    pixels = np.asarray(clear(58, TALL)).copy()
    y, x = np.mgrid[0:TALL, 0:58].astype(float)
    for middle, row, wide, tall in ((40, 21.4, 16, 3.4), (16, 22.6, 14, 3)):
        over, down = (x - middle) / wide, (y - row - beat * 0.5) / tall
        far, turned = np.hypot(over, down), np.arctan2(down, over)
        face = (far <= 0.97) & ~((np.abs(turned - 2.2) < 0.2 * far) & (far > 0.3))
        pixels[~face & np.pad(face, ((1, 0), (1, 0)))[:-1, :-1]] = (*WATERS[0], 255)
        pixels[face, :3], pixels[face, 3] = LEAF[np.where(over + down < -0.3, 3, np.where(over + down < 0.6, 2, 1))[face]], 255
        rim = face & ~np.pad(face, ((1, 0), (0, 0)))[:-1]
        pixels[rim, :3] = LEAF[np.where(over < 0.2, 4, 3)][rim]

    stalk(pixels, 28, (28, 13), -1)
    inks = dict(p=LOTUS[4], q=LOTUS[3], r=LOTUS[2], g=LEAF[3])
    for row, line in enumerate(BUD):
        for i, mark in enumerate(line):
            if mark != '.':
                dot(pixels, 25 + i, 6 + row, inks[mark])

    inks = dict(zip('wbe', FLY_INKS))
    for row, line in enumerate(FLY[beat]):
        for i, mark in enumerate(line):
            if mark != '.':
                dot(pixels, 26 + i, 2 + row, inks[mark])

    return Image.fromarray(pixels)


def reeds(beat):
    """Blades from one root under the screen's foot, two of them with a head, the outer ones bent over."""
    pixels, random = np.asarray(clear(38, TALL)).copy(), np.random.default_rng(23)
    for number in range(13):
        way = (number * 5 % 13) / 6 - 1
        long = (30 - abs(way) * 8) * random.uniform(0.78, 1)
        for up in np.arange(0, long, 0.5):
            share = up / long
            bend = way * (4 + 9 * share ** 2.2) + beat * share ** 2 * 1.2
            row, x = TALL + 3 - round(up * (1 - 0.22 * abs(way) * share ** 2)), round(19 + bend)
            dot(pixels, x + 1, row, LEAF[0])
            dot(pixels, x, row, LEAF[1 if number % 3 or share < 0.4 else 2])

    for x, row in ((15 + beat, 3), (25 + beat, 7)):
        for down in range(6):
            for i in range(2):
                dot(pixels, x + i, row + down, DEAD[0] if i or down > 3 else (70, 66, 44))

        dot(pixels, x, row - 1, LEAF[1])
        for down in range(6, TALL - row):
            dot(pixels, x + (0 if x < 19 else -1) * (down // 7), row + down, LEAF[1])

    return Image.fromarray(pixels)


def leaf_on_stalk(beat):
    """A lotus leaf that stands clear of the water seen from its side, a bowl with a torn lip, and one that has
    not opened yet beside it."""
    pixels = np.asarray(clear(50, TALL)).copy()
    stalk(pixels, 24, (20 + beat, 8), 2, (0, 1))
    stalk(pixels, 30, (43, 12), 1, (0, 1))

    y, x = np.mgrid[0:TALL, 0:50].astype(float)
    # it is tipped a little to the viewer: its face, its ribs, and the near side of it hanging over in folds
    over, down = (x - 19 - beat) / 17, (y - 5.4 - (x - 19) * 0.09) / 3.6
    far = np.hypot(over, down)
    hang = (np.abs(over) < 0.94) & (down > 0) & (down < 1 + np.sqrt(np.clip(1 - over ** 2, 0, 1)) * (0.5 + 0.3 * np.sin(x * 1.1)))
    # what is seen of its underside is paler than the dark it hangs over, but for the folds in it
    pixels[hang, :3], pixels[hang, 3] = LEAF[np.where(np.sin(x * 1.1) < -0.5, 0, 1)[hang]], 255
    face = far <= 1
    pixels[face, :3], pixels[face, 3] = LEAF[np.where(over + down * 0.5 < 0.25, 3, 2)[face]], 255

    for reach, sink in ((-0.8, -0.35), (-0.62, 0.6), (0.05, 0.72), (0.66, 0.5), (0.78, -0.3)):
        for share in np.linspace(0.16, 1, 24):
            row, column = round(5.4 + 0.09 * reach * 17 * share + sink * 3.6 * share), round(19 + beat + reach * 17 * share)
            dot(pixels, column, row, LEAF[4 if reach < 0 else 3])

    rim = face & ~np.pad(face, ((1, 0), (0, 0)))[:-1]
    pixels[rim, :3] = LEAF[np.where(over < 0.15, 5, 4)][rim]
    lip = face & ~np.pad(face, ((0, 1), (0, 0)))[1:]
    pixels[lip, :3] = LEAF[np.where(over < -0.2, 4, 3)][lip]
    for row, half in enumerate((0, 1, 1, 2, 2, 2, 1, 1, 0)):
        for x in range(43 - half, 44 + half):
            dot(pixels, x, 5 + row, LEAF[2 if x == 43 - half and row < 6 else 1 if x < 44 else 0])

    return Image.fromarray(pixels)


STANDING = (curled, shut_bud, reeds, leaf_on_stalk)
