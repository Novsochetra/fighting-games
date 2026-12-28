"""Sand as it lies in a yard: heaps that were tipped from baskets and slid, spills over a stone's edge,
sifted streaks, the prints of bare feet, duckboards, a shovel left standing.
"""
import numpy as np

from bc_ec_lib import given, small
from bc_kit_shade_matter import noise
from bc_kit_shade_yard import SAND
from bc_zone_yard_gantry import toned
from bc_zone_yard_tools import (TIMBER, beams, finished, laid_on, over, piece, ringed, tones_of)

# how far the loose sand of a floor stands over the ground
RISE = 6
GRIT = np.concatenate([SAND[:1], SAND])


def cone(size, top, seed, base=4.3):
    """One tipped heap: `top` is (middle, height, half width). Its slides fan out from the crest, the side
    away from the sun lies in its own shade, and its foot runs out flat."""
    width, height = size
    middle, tall, half = top
    y, x = np.mgrid[:height, :width] + 0.5
    x = x - middle
    up = height - y
    near = np.clip(1 - np.abs(x) / half, 0, 1)
    ragged = noise((width, 8), (7, 8), seed)[0] * 0.8
    outline = tall * (0.86 * near + 0.14 * near ** 0.35) + ragged * (near > 0.08)
    outline = np.minimum(outline, tall - 1.5)
    under = tall - up
    fan = x / (under + 4) * tall / half

    # every slide keeps to its own ray, so the streaks spread as the sand did
    rays = noise((160, height), (7, 26), seed + 1)[np.arange(height)[:, None], np.clip(fan * 46 + 80, 0, 159).astype(int)]
    drift = noise(size, (16, 6), seed + 2)
    side = np.clip((0.16 - fan + drift * 0.16) * 3.2, -1, 1)
    grain = noise(size, (2.2, 1.5), seed + 3)
    tones = base + side * 1.0 + rays * 0.75 - under / tall * 0.5 + (grain > 0.8) * 0.7 - (grain < -0.85) * 0.7
    tones = np.where(outline - up < 1.1, tones + 0.7, tones)

    return np.where(up <= outline, np.clip(tones, 1.3, 6.3), np.nan)


def heap(size, tops, seed, base=4.3):
    out = tones_of(*size)
    for i, top in enumerate(tops):
        out = over(out, cone(size, top, seed + i * 9, base))

    return out


def shovel(size, foot, seed=4):
    x, y = foot
    parts = [((x + 9, y - 25), (x, y), 2.4, 4.2), ((x + 6, y - 26), (x + 13, y - 23), 2.4, 4.4)]

    return beams(size, parts, seed)


def tipped_heap():
    """The cover of the first fight: big enough to hide a man, a shovel in its back, the sieve it all
    came through leaning on its foot."""
    size = (100, 56)
    sand = heap(size, [(53, 43, 34), (78, 26, 21), (30, 13, 15)], 3)
    whole = piece((shovel(size, (66, 27)), TIMBER), (ringed(sand), GRIT))
    sieve = toned(small(given('mason-things').crop((438, 5, 512, 54)), 0.5, 15))

    return laid_on(whole, (sieve, 1, size[1] - sieve.height))


def skin(width, seed, deep=10):
    """Loose sand over a floor's lip, `RISE` rows of it over the ground: low drifts, prints in them, and
    where two stones meet it has run down between."""
    height = RISE + deep + 6
    x = np.arange(width)
    ends = np.clip(np.minimum(x, width - 1 - x) / 22, 0, 1) ** 0.7
    top = RISE - ends * (2.6 + 2.6 * noise((width, 8), (34, 8), seed)[0] + 0.8 * noise((width, 8), (9, 8), seed + 1)[0])
    foot = RISE + ends * (deep - 3 + 3 * noise((width, 8), (17, 8), seed + 2)[0])
    random = np.random.default_rng(seed)
    for left in range(14, width - 14, 23):
        run = left + int(random.integers(-7, 8))
        for beside, less in ((0, 0), (1, 1), (-1, 3)):
            foot[run + beside] += max(0, int(random.integers(2, 6)) - less)

    y = np.arange(height)[:, None] + 0.5
    grain = noise((width, height), (3, 1.6), seed + 3)
    slides = noise((width, height), (7, 9), seed + 4)
    tones = 5.2 - (y - top[None]) / deep * 1.6 + (slides > 0.42) * 0.7 - (slides < -0.5) * 0.7 + (grain > 0.7) * 0.6 - (grain < -0.75) * 0.7
    tones = np.where(y < top[None] + 1, 6.3, np.where(y > foot[None] - 1, 2.4, tones))
    tones = np.where((y >= top[None]) & (y < foot[None]), np.clip(tones, 2, 6.4), np.nan)
    for left in range(24, width - 20, 11):
        row = int(top[left]) + 2
        if random.random() < 0.7:
            tones[row, left:left + 4] = 2.8
            tones[row + 1, left:left + 5] = 6.0

    whole = piece((tones, GRIT))

    return whole.crop((0, 0, width, whole.getbbox()[3]))


def spill(width, seed):
    """A skin of sand blown over the stones, two or three rows of it, its ends running out."""
    x = np.arange(width)
    rise = np.clip(np.minimum(x, width - 1 - x) / (width * 0.3), 0, 1) ** 0.6 * 3.4 + noise((width, 8), (13, 8), seed)[0] * 1.3
    up = 5 - (np.arange(5)[:, None] + 0.5)
    grain = noise((width, 5), (3, 2), seed + 1)
    tones = np.where(up <= rise[None], 4.6 + (rise[None] - up < 1) * 1.1 + (grain > 0.5) * 0.7 - (grain < -0.6) * 0.8, np.nan)
    tones[-1, width // 4:width * 3 // 4] = 4.0

    return piece((tones, GRIT))


def duckboard(width, seed):
    """Planks on two bearers, sand in their gaps."""
    size = (width, 7)
    random = np.random.default_rng(seed)
    parts, left = [((3, 5.5), (width - 3, 5.5), 3, 2.6)], 0
    while left < width - 6:
        wide = int(random.integers(13, 22))
        end = width if width - left - wide < 9 else left + wide
        parts.append(((left + 0.5, 2.5), (end - 0.5, 2.5), 3, float(random.choice((3.6, 4.2, 4.7)))))
        left = end + 1

    return piece((beams(size, parts, seed), TIMBER))


def pieces():
    drawn = {
        'yd-hide-sand': tipped_heap(), 'yd-spill-b': spill(38, 8),
        'yd-skin-a': skin(184, 21), 'yd-skin-b': skin(104, 33, 8), 'yd-duckboard': duckboard(66, 2),
    }

    return {name: {'frames': finished([picture])} for name, picture in drawn.items()}
