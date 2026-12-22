"""What the raid has left in the village: a dugout turned over for a barricade, the raiders' boat with
its loot under a tarp, the market's baskets kicked over."""
import numpy as np

from pd_zone_village_market import FRUIT, WEAVE, line
from pd_zone_village_matter import CANE, INK, blank, box, glow_on, inked, lay, letters
from pd_zone_village_water import TIMBER

SACK = [(78, 66, 54), (128, 112, 86), (170, 152, 116), (204, 188, 150)]
TARP = [(40, 48, 46), (62, 72, 64), (88, 98, 82), (118, 126, 102), (150, 154, 126)]
RAG = [(104, 26, 28), (158, 42, 38), (200, 66, 48)]
FOAM = (196, 204, 194)


def sack(canvas, left, foot, wide=13, tall=8):
    """A rice sack lying full, its ear tied at one end."""
    for x in range(wide):
        rise = round(tall * np.sin(np.pi * (x + 0.8) / (wide + 0.6)) ** 0.72)
        for y in range(rise):
            level = 3 - round(2.2 * x / wide) - (y < 2) + (y > rise - 3)
            canvas[foot - 1 - y, left + x] = (*SACK[int(np.clip(level, 0, 3))], 255)
    box(canvas, left + wide - 2, foot - tall, left + wide, foot - tall + 2, SACK[2])


def strakes(canvas, spot, long, tall):
    """An upturned hull from its side: five long boards that run from end to end and bend with its
    keel, each a tone of its own with its grain along it, a dark seam under each."""
    rng = np.random.default_rng(61)
    left, foot = spot
    own = (0.2, -0.5, 0.3, -0.2, 0.4)
    for x in range(long):
        along = 2 * x / (long - 1) - 1
        rise = 3 + (tall - 3) * (1 - abs(along) ** 2.1)
        edges = [round(rise * share) for share in (0, 0.24, 0.46, 0.66, 0.84, 1)]
        for board, (low, high) in enumerate(zip(edges, edges[1:])):
            for y in range(low, high):
                level = 2.2 + board * 0.62 + own[board] - 0.9 * along + rng.uniform(-0.25, 0.25)
                level -= 2 if y == low and high - low > 1 else 0
                level += 1.2 if board == 4 and y == high - 1 else 0
                canvas[foot - 1 - y, left + x] = (*TIMBER[int(np.clip(round(level), 0, 6))], 255)
    for _ in range(15):
        x, y, wide = int(rng.integers(6, long - 14)), int(rng.integers(2, tall - 2)), int(rng.integers(3, 9))
        for i in range(wide):
            spot_ = canvas[foot - 1 - y, left + x + i]
            if spot_[3]:
                spot_[:3] = (spot_[:3] * 0.8).astype(np.uint8)


def barricade():
    """A dugout turned over on the village's rice sacks, an oar stuck up behind it."""
    canvas = blank(58, 32)
    line(canvas, (11, 30), (4, 6), (TIMBER[4], TIMBER[2]), 2)
    for y, (start, end) in enumerate(((3, 6), (2, 6), (2, 7), (2, 7), (2, 7), (2, 7), (2, 7), (3, 7), (3, 7), (3, 6))):
        box(canvas, start, 1 + y, end, 2 + y, TIMBER[5 if y < 2 else 4])
        box(canvas, end - 1, 1 + y, end, 2 + y, TIMBER[2])
    for left, wide in ((8, 14), (36, 15)):
        sack(canvas, left, 30, wide, 8)
    strakes(canvas, (2, 25), 54, 15)
    inked(canvas)
    canvas[30, 5:55] = (12, 16, 20, 150)
    canvas[31, 8:51] = (12, 16, 20, 90)

    return canvas


JAR = ['.kkkkkk.', 'kllmmmdk', '.klmmdk.', '.kmmddk.', 'kllmmmdk', 'klmmmddk', 'klmmmddk', 'klmmdddk', 'klmmdddk', 'kmmmdddk']
JAR_INKS = {'k': INK, 'l': (188, 134, 96), 'm': (134, 82, 58), 'd': (82, 48, 38)}


# the tarp's top over what it hides, share of its length and rows up: a crate, a taller one on two
# sacks, a basket
HEAP = ((0, 2), (0.05, 9), (0.26, 10), (0.32, 16), (0.6, 17), (0.68, 11), (0.88, 9), (1, 2))


def tarp(canvas, left, right, foot):
    """Loot under a wet tarp drawn tight over its corners, folds falling from each, roped down."""
    wide = right - left
    shares, rows = zip(*HEAP)
    tops = [foot - round(np.interp(x / (wide - 1), shares, rows)) for x in range(wide)]
    folds = [round(share * wide) for share in shares[1:-1]]
    for x in range(wide):
        slope = tops[min(wide - 1, x + 2)] - tops[max(0, x - 2)]
        for y in range(tops[x], foot):
            near = min(abs(x - fold - (y - tops[x]) // 6) for fold in folds)
            level = 2.6 - 1.3 * x / wide - (slope > 2) + (slope < -2) * 0.9 - (near == 0) + (near == 1) * 0.6
            level += 1 if y == tops[x] else -0.8 if y > foot - 4 else 0
            canvas[y, left + x] = (*TARP[int(np.clip(round(level), 0, 4))], 255)
    for share in (0.18, 0.46, 0.78):
        x = round(wide * share)
        for y in range(tops[x], foot):
            canvas[y, left + min(wide - 1, x + (y - tops[x]) // 5)] = (*CANE[4 if y % 2 else 2], 255)


def loot_boat():
    """The raiders' boat lying low under what it carries, a jar the tarp has not covered at its bow, a
    pole with the red rag at its stern."""
    canvas = blank(76, 36)
    foot = 34
    line(canvas, (69, 26), (72, 2), (CANE[3], CANE[1]), 2)
    for y, row in enumerate(('.abccb', 'abbcb.', '.abba.', '..ab..', '..a...')):
        for x, letter in enumerate(row):
            if letter != '.':
                canvas[4 + y, 66 + x] = (*RAG['abc'.index(letter)], 255)
    lay(canvas, letters(JAR, JAR_INKS), 8, 12)
    tarp(canvas, 17, 61, 25)
    for x in range(76):
        along = 2 * x / 75 - 1
        top = 24 - round(7 * abs(along) ** 3.4)
        bottom = foot - round(8 * abs(along) ** 3)
        for y in range(top, bottom):
            level = 5 if y == top else 1 if y == top + 2 else 4 - (y - top) // 3 - (along > 0.4)
            level -= (x * 5 + y * 3) % 19 == 0
            canvas[y, x] = (*TIMBER[int(np.clip(level, 0, 6))], 255)
    # the lamp under the jar stage hangs over its bow
    glow_on(canvas, (6, 2), 36, 0.8)
    for x in range(2, 24):
        top = np.nonzero(canvas[:, x, 3])[0].min()
        canvas[top, x] = (*((246, 196, 118) if x < 14 else (198, 146, 92)), 255)
    inked(canvas, 'lrt')
    for x in range(8, 68):
        if x // 4 % 3:
            canvas[foot, x] = (*FOAM, 255)
            canvas[foot + 1, x] = (*FOAM, 110)

    return canvas


def tipped(rng, fruit, size=13):
    """A basket on its side, narrow at its foot and wide at its mouth, which faces right with what is
    left of the fruit in it."""
    canvas = blank(size + 6, size)
    middle = (size - 1) / 2
    for x in range(size + 1):
        half = middle * (0.6 + 0.4 * (x / size) ** 0.6) * (0.72 if x == 0 else 0.9 if x == 1 else 1)
        for y in range(round(size - 1 - 2 * half), size):
            share = (y - (size - 1 - 2 * half)) / (2 * half + 0.01)
            level = 3.2 - 2.6 * share - (x % 4 == 0) * 0.8 - ((x // 2 + y) % 2 == 0) * 0.7
            canvas[y, x] = (*WEAVE[int(np.clip(round(level), 0, 3))], 255)
    for y in range(size):
        deep = np.sqrt(max(0, 1 - ((y - middle) / (middle + 0.4)) ** 2))
        for x in range(size - 1, size + 1 + round(3 * deep)):
            inside = FRUIT[fruit][int(rng.integers(0, 3))] if y > size * 0.45 and rng.random() < 0.75 else WEAVE[0]
            canvas[y, x] = (*inside, 255)
        canvas[y, size + round(3 * deep)] = (*WEAVE[3 if y < size * 0.55 else 2], 255)

    return inked(canvas)


def spilt():
    """Two of the market's baskets kicked over on the boards, the mangoes and limes rolled out."""
    rng = np.random.default_rng(23)
    canvas = blank(52, 17)
    lay(canvas, tipped(rng, 'mango'), 1, 2)
    lay(canvas, tipped(rng, 'lime', 10)[:, ::-1], 37, 5)
    ball = ['.kk.', 'klmk', 'kmdk', '.kk.']
    for fruit, x, y in (('mango', 18, 11), ('mango', 22, 10), ('mango', 26, 11), ('lime', 32, 11), ('mango', 21, 7),
                        ('lime', 34, 8)):
        ramp = FRUIT[fruit]
        lay(canvas, letters(ball, {'k': ramp[0], 'l': ramp[3], 'm': ramp[2], 'd': ramp[1]}), x, y)
    canvas[15, 2:50] = (12, 16, 20, 150)
    canvas[16, 5:46] = (12, 16, 20, 90)

    return canvas


RAID = {'barricade': barricade, 'loot-boat': loot_boat, 'spilt-baskets': spilt}
