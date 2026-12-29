"""What stands in the river behind the Riverbank's road, in two depths, and what stands before it: the
fishers' landing at the start, open water behind the wheel, one stand of giant bamboo, then low bars and
the raiders' boats, so that the hill has the right of the picture to itself.

A layer's column is on the screen at `column - (camera + 300) * parallax`, the camera counted from the
zone's left wall.

    PYTHONDONTWRITEBYTECODE=1 nice -n 10 ~/flux3-env/bin/python pb_zone_river_layers.py
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from pb_art import pieces, save
from pb_dress_day_ordered import olive, ordered
from pb_dress_day_tools import calm, graded, small
from pb_layers_day_kit import blank, folded, laid_on, mirrored, rgb, toward
from pb_layers_day_stands import AIR, moored, stand
from pb_layers_day_water import RIVER, Afloat
from pb_layers_day_kit import aired, ramp

WATER = ramp(RIVER)
WIDTHS = {'trees-day': 479, 'bridge-boats': 540, 'camp-things': 441, 'front-plants': 540, 'bamboo-bridge': 418}


@lru_cache(maxsize=None)
def parts(name):
    return tuple(pieces(ordered(name, WIDTHS[name])))


def thing(name, index, factor=1.0, share=0.1, soft=0.8):
    """An ordered piece at `factor` of its size, `share` of the way into the air, its colours calmed."""
    piece = olive(calm(parts(name)[index]))
    piece = graded(piece, (0.96, 0.98, 1.0), soft)
    piece = small(piece, factor=factor) if factor < 1 else piece

    return aired(piece, AIR, share, 28)


def plain_prow(boat):
    """The painter gave the hull a blue eye at each end: it reads as a stray speck at this size."""
    pixels = np.asarray(boat).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    rows = np.arange(len(pixels))[:, None]
    odd = (blue > red + 40) & (rows < len(pixels) * 0.62)
    pixels[odd, :3] = (124, 74, 52)

    return Image.fromarray(pixels)


def dressed(name, factor, share):
    from pb_art import BACKDROPS

    piece = Image.open(BACKDROPS / 'dress' / f'{name}.png').convert('RGBA')

    return aired(small(piece, factor=factor), AIR, share, 24)


SAND = [rgb(value).astype(int) for value in ('#efe0b2', '#dcc894', '#c3ab74', '#a08c5e', '#7b7450')]
BLADES = [rgb(value).astype(int) for value in ('#4f5b3a', '#6d7441', '#91904b', '#b7ac5f', '#d9ca84')]


def bar(width, seed=2, tall=7, thick=0.5):
    """A low bar of sand that runs out at both ends, grass in tufts on its back and none along whole
    stretches; `thick` is how much of it is grown over."""
    chance = np.random.default_rng(seed * 13 + 1)
    high = 16 + tall
    out = np.zeros((high, width, 4), np.uint8)
    across = np.linspace(0, 1, width)
    wave = 0.7 * np.sin(across * 17 + seed) + 0.5 * np.sin(across * 41 + seed * 2)
    back = np.clip(np.sin(np.pi * across) ** 0.45 * tall + wave, 1, tall).round().astype(int)
    for x in range(width):
        for step in range(back[x]):
            row = high - back[x] + step
            tone = 0 if step == 0 else 1 if step == 1 else 2 if row < high - 2 else 3
            tone += (step > 1 and (x * 7 + row * 13 + seed) % 11 == 0) + (row == high - 1)
            out[row, x] = (*SAND[min(tone, 4)], 255)

    x = int(width * 0.12)
    while x < width * 0.9:
        if chance.random() < thick:
            tuft(out, (x, high - back[x]), int(chance.integers(3, 9)), chance)
        x += int(chance.integers(3, 13))

    return Image.fromarray(out, 'RGBA')


def tuft(out, root, tall, chance):
    x, foot = root
    for blade in range(-2, 3):
        long = max(2, tall - abs(blade) * 2 + int(chance.integers(-1, 2)))
        for step in range(long):
            lean = round(blade * step / 4)
            row, column = foot - step, x + blade + lean
            if 0 <= row < len(out) and 0 <= column < out.shape[1]:
                shade = min(4, 1 + round(step / long * 3) + (blade < 0))
                out[row, column] = (*BLADES[shade if step else 0], 255)


def shore():
    """The far side of the open water, 0.25 as fast as the road: a village at the left, moored boats."""
    river = Afloat(800, WATER, seed=2)
    air = lambda piece, share=0.14: aired(piece, AIR, share, 24)

    river.add(air(bar(120, 2, 5)), -14, 152, 0.5)
    river.add(dressed('stilt-house', 0.42, 0.3), 186, 141, 0.45)
    river.add(dressed('stilt-house', 0.34, 0.34), 226, 139, 0.45)
    river.add(air(stand('bamboo', 190), 0.24), 128, 140, 0.4)
    river.add(air(bar(150, 5, 5), 0.22), 122, 143, 0.5)

    river.add(air(bar(118, 7, 4), 0.18), 424, 145, 0.5)
    river.add(air(bar(76, 9, 4), 0.2), 588, 141, 0.5)
    river.add(air(bar(120, 3, 4), 0.18), 690, 146, 0.5)
    for boat, x, line in ((1, 300, 142), (0, 356, 152), (1, 520, 139)):
        river.add(air(moored(boat), 0.12), x, line, 0.5)

    return river.painted(36)


def stakes(count, apart, seed):
    """A fish trap: a bent row of thin poles in the water, a line of split bamboo tied along them."""
    chance = np.random.default_rng(seed)
    tall = [int(chance.integers(13, 21)) for _ in range(count)]
    out = np.zeros((24, count * apart + 4, 4), np.uint8)
    for i, high in enumerate(tall):
        x = 1 + i * apart + int(chance.integers(0, 2))
        out[24 - high:, x] = (*rgb('#7f7748').astype(int), 255)
        out[24 - high:, x + 1] = (*rgb('#4d553c').astype(int), 255)
        out[24 - high, x] = (*rgb('#c9ba7c').astype(int), 255)
    for x in range(1, (count - 1) * apart + 2):
        out[14 + (x // 11) % 2, x] = (*rgb('#8f8650').astype(int), 255)
        if (x // 3) % 2:
            out[19, x] = (*rgb('#6d6a45').astype(int), 255)

    return Image.fromarray(out, 'RGBA')


def standing():
    """0.55 as fast as the road."""
    river = Afloat(1184, WATER, seed=3)

    river.add(thing('trees-day', 1, 0.86, 0.14), 34, 170, 0.4)
    river.add(bar(150, 4, 7, 0.75), 2, 174, 0.5)
    river.add(dressed('stilt-house', 0.86, 0.1), 190, 172, 0.4)
    river.add(bar(112, 6, 6, 0.6), 176, 175, 0.5)
    river.add(plain_prow(thing('bridge-boats', 0, 0.66, 0.1, 0.72)), 254, 180, 0.4)

    river.add(bar(96, 9, 5, 0.8), 440, 172, 0.5)

    river.add(thing('trees-day', 0, 0.84, 0.16), 602, 172, 0.36)
    river.add(bar(170, 8, 7, 0.8), 556, 177, 0.5)

    river.add(stakes(11, 10, 9), 776, 180, 0.5)
    river.add(bar(120, 11, 5, 0.6), 858, 173, 0.5)
    river.add(bar(150, 13, 6, 0.7), 1052, 178, 0.5)

    return river.painted(44)


def dark(piece, share=0.5):
    """The front stands in its own shade: deep teal, a little of the light left on its edges."""
    return folded(toward(graded(calm(piece), (0.86, 0.92, 0.94), 0.72), rgb('#1f3d3a'), share), 12)


FRONT_WIDE = 2147
# (which of the front plants, the column it begins on, how many rows stand under the screen's foot)
REEDS = ((2, 6, 8), (0, 420, 24), (2, 462, 14), (3, 990, 26), (2, 1036, 14), (1, 1286, 26), (0, 1556, 30),
         (2, 2032, 12), (3, 2066, 20))


def front():
    """1.25 as fast as the road: one low dark clump to a screen."""
    out = blank(FRONT_WIDE)
    for i, (index, x, sunk) in enumerate(REEDS):
        piece = dark(parts('front-plants')[index])
        laid_on(out, mirrored(piece) if i % 3 == 1 else piece, x, 216 + sunk)

    return folded(out, 20)


if __name__ == '__main__':
    for name, picture in (('shore', shore()), ('standing', standing()), ('reeds', front())):
        print(name, picture.size)
        save(picture, f'river-{name}.png')
