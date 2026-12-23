"""The marigolds somebody still hangs in the niche: one string over two stone hooks let into its back, each head a few
petals in the light of the candles under it, and its shade on the wall behind (bm_scene_pass_niche.py)."""
import numpy as np

from bm_inks import LOTUS, MARIGOLD
from bm_kit_pass_inks import MOSS, SLATE

# two hooks in the niche, how deep the string sags and where, and how long its two tails are
PEGS, SAG, TAILS = ((26, 24), (71, 27)), (0.6, 18), (11, 24)
JASMINE = LOTUS[4], LOTUS[5]


def bloom(pixels, x, y, random, warm, half=2.3):
    """One marigold: a round head of petals a pixel each, lit from the upper left, no two the same."""
    left, top = round(x), round(y)
    for down in range(-3, 4):
        for across in range(-3, 4):
            far = np.hypot(across, down)
            if far > half + 0.25 * random.random():
                continue

            tone = 3.2 - 0.85 * (across + down) / half - 0.9 * (far > half - 0.8) + random.choice((-1, 0, 0, 0, 1))
            # the candles under it light it from below as well
            tone += 1.6 * (warm and down > 0)
            pixels[top + down, left + across] = (*MARIGOLD[int(np.clip(round(tone), 0, 5))], 255)


def strung(pixels, way, random, warm=False):
    """Heads close together on a string, a white bud of jasmine between every few."""
    long = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(way, axis=0).T))])
    for i, at in enumerate(np.arange(0, long[-1], 4.6)):
        x, y = (np.interp(at, long, way[:, axis]) for axis in (0, 1))
        bloom(pixels, x, y, random, warm, 2.4 if i % 4 else 1.9)
        if i % 4 == 2:
            row, column = round(y) - 1, round(x) + 2
            pixels[row, column:column + 2] = (*JASMINE[1], 255)
            pixels[row + 1, column] = (*JASMINE[0], 255)


# a hook, its lip on the row the string goes over: the block it is cut from, its horn turned up, its own shade
HOOK = ('.koook.', 'kommndk', 'kmmnndk', 'kndddkk', '.kkkkk.')
TONES = dict(k=0, d=2, n=3, m=4, o=6)
# how far off the wall the string hangs, by where its shade falls, and how dark that is
FALLS, SHADED = (3, 2), 0.66


def shaded(pixels, before):
    """What hangs lies on the wall behind it as a shade of its own shape."""
    hangs = (pixels != before).any(-1)
    shade = np.roll(hangs, FALLS[::-1], (0, 1)) & ~hangs & (pixels[..., 3] > 0)
    pixels[shade, :3] = (before[shade, :3] * SHADED).round()


def hooks(pixels):
    for x, y in PEGS:
        for row, line in enumerate(HOOK):
            for column, letter in enumerate(line):
                if letter != '.':
                    pixels[y - 4 + row, x - 3 + column] = (*SLATE[TONES[letter]], 255)


def garland(pixels):
    """One string over two hooks: a deep uneven swag, a short tail and a longer one."""
    before = pixels.copy()
    random = np.random.default_rng(6)
    (left, high), (right, low) = PEGS
    share = np.linspace(0, 1, 60)
    low_at, deep = SAG
    sag = deep * (1 - np.where(share < low_at, np.abs(1 - share / low_at) ** 2.1, np.abs((share - low_at) / (1 - low_at)) ** 2.4))
    way = np.column_stack([left + (right - left) * share, high + (low - high) * share + sag])
    for (x, y), long, lean in zip(PEGS, TAILS, (-1.5, 1.8)):
        drop = np.linspace(0, 1, 20)
        strung(pixels, np.column_stack([x + lean * drop, y + long * drop]), random)
        # a bigger head and two leaves close each tail
        tip, foot = round(x + lean), round(y + long) + 3
        for across, down, colour in ((-2, 1, 1), (2, 1, 1), (-1, 2, 2), (1, 2, 1), (0, 3, 1)):
            pixels[foot + down, tip + across] = (*TASSEL[colour], 255)

        bloom(pixels, tip, foot, random, False)

    strung(pixels, way, random, warm=True)
    hooks(pixels)
    shaded(pixels, before)


TASSEL = MOSS[2:5]
