"""What breaks the Ravine's wide rock faces, so they read as the sides of a gorge and not as a laid wall: a fault that runs aslant through every joint, a ledge still holding its straw, a seep's dry stain;
and the shade a noon sun throws from what stands on the rims, down to the lower right.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_dress_kit import trimmed
from sp_layers_west_kit import image, strip, turned
from sp_zone_ravine_stones import ART, stone

JOINT, DEEP = (32, 42, 54), (24, 32, 44)
LIP = (230, 166, 108)
CAST = (28, 56, 70)
# the sun's slope: how far a shadow has gone right for each row it falls
LEAN = 0.45


def fault(wide, tall, seed, side=1):
    """a crack aslant through course after course, its lower side slipped: dark, its far edge in the sun"""
    chance = np.random.default_rng(seed)
    values = np.zeros((tall, wide, 4), float)
    x = 3.0 if side > 0 else wide - 5.0
    for y in range(tall):
        run = chance.choice((0, 0.4, 1.1, 2.2), p=(0.25, 0.35, 0.25, 0.15)) * (wide - 8) / tall * 1.35
        deep = 3 if 0.2 < y / tall < 0.7 and chance.random() < 0.75 else 2
        first, last = sorted((round(x), round(x + side * run)))
        for column in range(max(0, first), min(wide, last + deep)):
            values[y, column] = (*(DEEP if column > first else JOINT), 255)

        if last + deep < wide and chance.random() < 0.7:
            values[y, last + deep] = (*LIP, 255)

        x = float(np.clip(x + side * run, 1, wide - 4))
        if chance.random() < 0.07:
            for step in range(int(chance.integers(3, 8))):
                at = first - step if side > 0 else last + deep + step
                if 0 <= at < wide and y + step // 2 < tall:
                    values[y + step // 2, at] = (*JOINT, 255)

    return image(values)


def seep(wide, tall, seed):
    """where water comes out in the rains: dark at the joint, then runs of white salt down the stone"""
    chance = np.random.default_rng(seed)
    values = np.zeros((tall, wide, 4), float)
    for x in range(wide):
        across = 1 - abs(2 * x / (wide - 1) - 1)
        long = tall * (0.35 + 0.65 * across) * chance.uniform(0.6, 1)
        salt = chance.random() < 0.42
        for y in range(round(long)):
            fade = 1 - y / long
            values[y, x] = (*((214, 200, 170) if salt else (44, 62, 70)), 190 * fade ** 0.7 * (0.75 if salt else 0.7))

    values[:2, 1:-1] = (*DEEP, 235)

    return image(values)


def ledge(parts, wide, turf_from):
    """`parts` (stone, x, turned) under one length of the rims' own straw, its shade on the wall below"""
    mat = Image.open(ART / 'top-sp-ravine.png').convert('RGBA')
    turf = mat.crop((turf_from, 12, turf_from + wide - 4, 25))
    stones = [(turned(stone(name)) if over else stone(name), x, 6 + stone(name).height) for name, x, over in parts]
    under = max(foot for _, _, foot in stones)
    whole = Image.new('RGBA', (wide, under + 9))
    for i in range(3):
        band = Image.new('RGBA', (wide - 8 - i * 6, 3), (*DEEP, 120 - i * 36))
        whole.alpha_composite(band, (6 + i * 4, under + i * 3))

    whole.alpha_composite(strip(wide, stones, height=under + 1))
    whole.alpha_composite(turf, (2, 0))

    return whole


def cast(wide, down, limit=None, turf=9):
    """`wide` of shade across the straw and on `down` the face under it, thinner the further it falls; none of
    it past `limit`, where the rock ends"""
    out = np.zeros((turf + down, wide + round((turf + down) * LEAN) + 2, 4), float)
    for y in range(out.shape[0]):
        share = max(0, y - turf) / max(1, down)
        cover = 104 if y < turf else 92 if share < 0.34 else 62 if share < 0.67 else 32
        left = round(y * LEAN) // 2 * 2
        out[y, left:left + wide] = (*CAST, cover)

    return image(out[:, :limit])


def build():
    return {
        'ra-fault-a': fault(38, 50, 3), 'ra-fault-b': fault(34, 58, 11, side=-1),
        'ra-seep-a': seep(15, 34, 4), 'ra-seep-b': seep(10, 24, 9),
        'ra-ledge-a': ledge([('flat', 2, False), ('nub', 30, True)], 50, 118),
        'ra-ledge-b': ledge([('dome', 0, True)], 44, 250),
        'ra-cast-crown': cast(18, 0, 16), 'ra-cast-tree': cast(16, 44, 16), 'ra-cast-deck': cast(60, 14, 74),
        'ra-cast-tower': cast(62, 12, 66),
    }
