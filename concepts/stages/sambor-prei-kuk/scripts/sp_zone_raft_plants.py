"""Plants of the old moat's edge, each drawn afresh so no clump is stamped twice: reeds bent by the wind with a
broken blade among them, broad-leaved arum, and dry sedge on a stone. Called by sp_zone_raft.py and
sp_zone_raft_isles.py.
"""
import numpy as np
from PIL import Image

from sp_zone_raft_lotus import put

REED = [(38, 58, 50), (74, 84, 50), (116, 116, 62), (166, 154, 84), (212, 192, 120)]
ARUM = [(24, 52, 54), (44, 76, 62), (80, 104, 66), (118, 138, 80), (164, 174, 104)]
SEDGE = [(84, 66, 46), (138, 108, 62), (186, 150, 86), (224, 194, 124)]


def blade(out, x, foot, long, lean, tones, broken=False):
    # a blade bows further over the higher it goes; a broken one drops back from its knee
    knee = round(long * 0.62) if broken else long
    for i in range(knee):
        share = i / long
        column = round(x + lean * share ** 1.8)
        put(out, column, foot - i, tones[min(len(tones) - 1, 1 + int(share * (len(tones) - 1)))])
        if share < 0.16:
            put(out, column + 1, foot - i, tones[0])

    if broken:
        top, side = foot - knee, 1 if lean >= 0 else -1
        start = round(x + lean * 0.62 ** 1.8)
        for i in range(round(long * 0.36)):
            put(out, start + side * (i + 1) * 2 // 3, top + i * 2 // 3, tones[-2])


def canvas(wide, tall):
    return np.zeros((tall, wide, 4), np.uint8)


def picture(out):
    done = Image.fromarray(out, 'RGBA')

    return done.crop(done.getbbox())


def bent_reeds(tall, lean, seed, blades=11):
    rng = np.random.default_rng(seed)
    out = canvas(tall + 2 * abs(lean) + 24, tall + 3)
    middle = out.shape[1] // 2
    for number in range(blades):
        x = middle + int(rng.integers(-8, 9))
        long = int(tall * rng.uniform(0.55, 1.0))
        own = lean * rng.uniform(0.3, 1.3) + (x - middle) * 0.9
        blade(out, x, tall + 1, long, own, REED, broken=number % 4 == 2)

    return picture(out)


def broad_leaf(out, x, y, wide, side, light):
    # a heart-shaped leaf hanging from its stalk, side on: broad at the shoulder, its tip down and away
    tall = round(wide * 1.1)
    for down in range(tall):
        share = down / tall
        half = wide / 2 * ((1 - share) / 0.76) ** 0.8 if share > 0.24 else wide / 2 * (0.4 + 2.5 * share)
        middle = x + side * share * wide * 0.45
        for dx in range(-round(half), round(half) + 1):
            tone = 3 - (dx > half * 0.2) - (share > 0.6) - (dx == 0) + (dx < 0 and share < 0.2)
            put(out, round(middle + dx), y + down, ARUM[int(np.clip(tone + light, 0, 4))])


def arum(tall, seed, leaves=6):
    rng = np.random.default_rng(seed)
    out = canvas(tall * 2 + 16, tall + 3)
    middle = out.shape[1] // 2
    for number in range(leaves):
        side = 1 if number % 2 else -1
        reach, high = side * rng.uniform(0.12, 0.5) * tall, tall * rng.uniform(0.55, 1.0)
        for i in range(round(high)):
            share = i / high
            put(out, round(middle + reach * share ** 1.5), tall + 1 - i, ARUM[1 if side > 0 else 2])

        wide = int(rng.integers(8, 12))
        broad_leaf(out, round(middle + reach), round(tall + 1 - high), wide, side, 0 if number > 1 else -1)

    return picture(out)


def sedge(tall, seed, blades=15, tones=SEDGE):
    rng = np.random.default_rng(seed)
    out = canvas(tall * 2 + 12, tall + 3)
    middle = out.shape[1] // 2
    for _ in range(blades):
        lean = rng.uniform(-0.75, 0.75) * tall
        blade(out, middle + round(lean * 0.25), tall + 1, int(tall * rng.uniform(0.5, 1)), lean * 0.7, tones)

    return picture(out)
