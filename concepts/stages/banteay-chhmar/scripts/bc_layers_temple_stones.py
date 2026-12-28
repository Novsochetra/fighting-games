"""Loose stone and gear in the layers: heaps of fallen blocks, neat stacks on bearers, sheer-leg cranes,
lamps on poles with a stepped glow. Drawn on whole pixels in the ramp of the plane they stand in.
"""
import numpy as np
from PIL import ImageDraw

from bc_layers_temple_kit import canvas, field, image
from bc_layers_temple_masonry import CLEAR, block, laid


def inked(tones, ramp):
    out = np.zeros((*tones.shape, 4), np.uint8)
    solid = tones != CLEAR
    out[solid, :3] = np.array(ramp, np.uint8)[tones[solid]]
    out[solid, 3] = 255

    return image(out)


def tilted(tones, slope):
    """A block that lies aslant: its columns slide down a pixel now and then."""
    height, width = tones.shape
    drop = np.round(np.arange(width) * slope).astype(int)
    drop -= drop.min()
    out = np.full((height + drop.max(), width), CLEAR)
    for x in range(width):
        out[drop[x]:drop[x] + height, x] = tones[:, x]

    return out


def heap(width, tall, ramp, seed, sizes=(13, 27)):
    """Fallen blocks piled up: course on course, each shorter than the last, some aslant on the ends."""
    rng = np.random.default_rng(seed)
    base = np.full((tall + 6, width), CLEAR)
    foot, left, right = tall + 6, 0, width
    while foot > 8 and right - left > sizes[0]:
        high = int(rng.integers(8, 14))
        x = left + int(rng.integers(0, 6))
        while x < right - 7:
            wide = min(int(rng.integers(*sizes)), right - x)
            stone = block(wide, high + int(rng.integers(-1, 3)), rng, int(rng.choice([2, 2, 2, 3, 1])))
            if x - left < 10 or right - x - wide < 10:
                stone = tilted(stone, rng.uniform(-0.28, 0.28))

            laid(base, stone, x, foot - stone.shape[0] + 1)
            x += wide - 1 + int(rng.random() < 0.2) * int(rng.integers(1, 5))

        foot -= high - 1
        left += int(rng.integers(4, max(5, width // 7)))
        right -= int(rng.integers(4, max(5, width // 7)))

    return inked(base, ramp)


def stack(width, rows, ramp, seed):
    """Sorted stones in level courses, not all as wide as the row under them."""
    rng = np.random.default_rng(seed)
    tall = rows * 13 + 6
    base = np.full((tall, width), CLEAR)
    for row in range(rows):
        high = 12
        inset = int(rng.integers(0, 4)) * row // 2
        x = inset
        while x < width - inset - 6:
            wide = min(int(rng.integers(16, 30)), width - inset - x)
            laid(base, block(wide, high, rng, int(rng.choice([2, 2, 3]))), x, tall - 5 - (row + 1) * 13 + 1)
            x += wide

    base[tall - 5:, 6:12] = 1
    base[tall - 5:, width - 12:width - 6] = 1

    return inked(base, ramp)


def crane(tall, reach, ramp, load=None):
    """Two poles that lean together, a stay behind them, a rope over the top and what hangs from it."""
    out = canvas(reach * 2 + 26, tall)
    draw = ImageDraw.Draw(out)
    dark, mid, lit = ramp[0], ramp[1], ramp[2]
    top = (reach + 10, 5)
    for foot, colour, wide in (((reach * 2 + 22, tall), dark, 2), ((2, tall), mid, 3), ((reach + 16, tall), mid, 3)):
        draw.line((*top, *foot), fill=(*colour, 255), width=wide)

    draw.line((top[0] - 1, top[1], 1, tall), fill=(*lit, 255), width=1)
    draw.line((top[0] - 4, 3, top[0] + 5, 3), fill=(*mid, 255), width=3)
    if load:
        x = top[0] - 1
        foot = int(tall * 0.62)
        draw.line((x, 6, x, foot), fill=(*lit, 255), width=1)
        draw.line((x, foot, x - load.width // 2 + 2, foot + 7), fill=(*lit, 255))
        draw.line((x, foot, x + load.width // 2 - 3, foot + 7), fill=(*lit, 255))
        out.alpha_composite(load, (x - load.width // 2, foot + 7))

    return out


GLOW = [(0.34, 150), (0.6, 84), (0.82, 44), (1.0, 22)]


def halo(radius, colour, seed=3):
    """Light round a lamp in four flat rings, each edge a little worn, thinner toward the outside."""
    size = radius * 2 + 1
    down, across = np.mgrid[:size, :size] - radius
    away = np.hypot(down * 1.12, across) / radius + (field((size, size), 5, seed) - 0.5) * 0.14
    values = np.zeros((size, size, 4), np.uint8)
    for share, strength in reversed(GLOW):
        values[away < share] = (*colour, strength)

    return image(values)


def lamp(tall, ramp, flame, turned=False):
    """A bamboo pole with an arm and a small clay lamp under it."""
    out = canvas(20, tall)
    draw = ImageDraw.Draw(out)
    pole, arm = (15, 4) if turned else (4, 15)
    draw.line((pole, 2, pole, tall), fill=(*ramp[1], 255), width=2)
    draw.line((pole - 1, 2, pole - 1, tall), fill=(*ramp[2], 255))
    draw.line((min(pole, arm), 4, max(pole, arm), 4), fill=(*ramp[2], 255))
    draw.line((arm, 5, arm, 9), fill=(*ramp[1], 255))
    draw.rectangle((arm - 2, 12, arm + 2, 14), fill=(*ramp[1], 255))
    draw.line((arm, 9, arm, 11), fill=(*flame, 255))

    return out
