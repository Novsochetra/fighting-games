"""What breaks the far bank's level line: reeds that stand out into the water in clumps, stones, a little
landing with a canoe at the fisher's hut, lotus lying off it."""
import numpy as np
from PIL import Image

from bm_inks import OLD_TIMBER, in_light
from bm_scene_crossing_pads import island
from bm_scene_crossing_parts import RAMPS, SHORE, WATERS
from bm_scene_crossing_spits import hazy

# (middle, how broad, how tall) of the clumps, most at the ends of the spits and where the bank is wild
REEDS = ((14, 16, 7), (64, 14, 6), (84, 8, 5), (168, 20, 9), (186, 10, 6), (222, 8, 5), (304, 14, 8), (366, 18, 10),
         (424, 24, 10), (442, 10, 6), (508, 22, 10), (566, 12, 8), (586, 26, 11), (640, 10, 7), (682, 24, 11), (706, 30, 12), (762, 18, 10))
STONES = ((134, 6, 3), (316, 7, 3), (324, 4, 2), (454, 5, 2), (494, 8, 3), (604, 8, 4), (736, 7, 3))
# lotus off the bank, an island each: (from, to)
FIELDS = ((176, 238), (376, 436), (520, 586), (690, 750))
HUT_LANDING = 262


def dab(pixels, y, x, colour):
    if 0 <= x < pixels.shape[1]:
        pixels[y, x] = (*np.round(colour).astype(np.uint8), 255)


def reeds(pixels, clump, random, edge):
    """Blades one beside the other, the middle ones the tallest, their foot dark in the water and a torn
    bright line before it."""
    middle, broad, tall = clump
    leaf = RAMPS['leaf']
    foot = edge[middle] + 1 + (broad > 16)
    for x in range(middle - broad // 2, middle + broad // 2 + 1):
        share = 1 - (abs(x - middle) / (broad / 2 + 1)) ** 2
        high = int(tall * share * random.uniform(0.55, 1.1))
        lean = int(random.integers(-1, 2))
        for up in range(high + 1):
            step = 5 if up == high else 4 if (x + up) % 3 else 3
            step = step if up > (x * 3 % 4) else 2
            dab(pixels, foot - up, x + (lean if up > high * 0.6 else 0), hazy(leaf[step], x))

    for x in range(middle - broad // 2 - 2, middle + broad // 2 + 4):
        if random.uniform() < 0.7:
            dab(pixels, foot + 1, x, WATERS[6 if random.uniform() < 0.6 else 4])


def stone(pixels, spot, edge):
    x, wide, tall = spot
    foot = edge[x] + 1
    ramp = RAMPS['stone']
    for up in range(tall):
        for across in range(up // 2, wide - up // 2):
            step = 6 if up == tall - 1 else 5 if across < wide // 3 else 3
            dab(pixels, foot - up, x + across, hazy(ramp[step], x))

    for across in range(-1, wide + 2):
        dab(pixels, foot + 1, x + across, WATERS[6 if across % 4 else 2])


def landing(pixels, x=HUT_LANDING):
    """Two boards on three poles, and the canoe of whoever lives there tied to the last."""
    wood = in_light(OLD_TIMBER, 'moat')
    for across in range(18):
        dab(pixels, SHORE - 1, x + across, hazy(wood[5], x))
        dab(pixels, SHORE, x + across, hazy(wood[2], x))

    for pole in (2, 9, 16):
        for down in range(5):
            dab(pixels, SHORE - 2 + down, x + pole, hazy(wood[3 if down < 3 else 1], x))

    for across in range(17):
        end = across in (0, 16)
        dab(pixels, SHORE + 2 - end, x + 20 + across, hazy(wood[4], x))
        if not end:
            dab(pixels, SHORE + 3, x + 20 + across, hazy(wood[1], x))


def bank_life(image, edge, seed=15):
    out = image
    for i, (left, right) in enumerate(FIELDS):
        island(out, (left, SHORE + 5, right, SHORE + 9), seed + i, (3, 5), (0.5, 0.36), 2)

    pixels = np.asarray(out).copy()
    random = np.random.default_rng(seed)
    for spot in STONES:
        stone(pixels, spot, edge)

    for clump in REEDS:
        reeds(pixels, clump, random, edge)

    landing(pixels)

    return Image.fromarray(pixels)
