"""Still water seen across: level strokes that grow longer and further apart the nearer they lie, the sky's
light on the far side and on the left, reeds' and towers' reflections as broken columns, small lotus pads.
"""
import numpy as np

from sp_layers_west_kit import folded, image, rgba, sheet
from sp_art import shrunk

TEAL = {'far': (196, 214, 196), 'near': (70, 122, 118), 'light': (238, 240, 214), 'deep': (44, 92, 98)}
PADS = [(50, 345, 340, 480), (435, 250, 720, 355), (800, 325, 1115, 470)]


def strokes(values, rng, colour, *, count, share, longest):
    # `share` = how far down each stroke may lie, as a pair of 0 to 1; longer with every row nearer
    height, width = values.shape[:2]
    for _ in range(count):
        down = rng.uniform(*share) ** 1.4
        y = min(height - 1, int(down * height))
        length = int((2 + down * longest) * rng.uniform(0.5, 1.3))
        x = int(rng.integers(-length, width))
        cover = 0.4 + 0.5 * rng.random()
        run = values[y, max(0, x):max(0, x + length)]
        run += (np.array(colour) - run) * cover


def still_water(width, rows, seed, colours=TEAL, *, lit=1.0):
    rng = np.random.default_rng(seed)
    down = np.linspace(0, 1, rows)[:, None, None] ** 0.8
    values = np.array(colours['far']) + (np.array(colours['near']) - np.array(colours['far'])) * np.repeat(down, width, axis=1)
    values = np.floor(values / 10) * 10
    area = width * rows
    strokes(values, rng, colours['deep'], count=area // 80, share=(0.1, 1), longest=26)
    strokes(values, rng, colours['far'], count=area // 90, share=(0, 1), longest=22)
    strokes(values, rng, colours['light'], count=int(area * lit / 260), share=(0, 0.9), longest=16)

    return np.dstack([values, np.full(values.shape[:2], 255.0)])


def mirrored(water, picture, x, share=0.5):
    # what stands on the far bank, upside down and broken into level strips by the ripple
    values, rng = rgba(picture)[::-1], np.random.default_rng(picture.width)
    rows = min(len(values), len(water))
    for y in range(rows):
        shift = x + int(round(np.sin(y * 1.9) * (0.5 + y * 0.09)))
        whole = np.repeat(rng.random(picture.width // 7 + 1) > 0.24, 7)[:picture.width]
        columns = np.nonzero((values[y, :, 3] > 0) & whole)[0]
        columns = columns[(columns + shift >= 0) & (columns + shift < water.shape[1])]
        under = water[y, columns + shift, :3]
        water[y, columns + shift, :3] = under + (values[y, columns, :3] - under) * share * (1 - y / rows) ** 0.7

    return water


def pads(height=9):
    # lotus islands, small as they are far
    whole = sheet('moat-surface')
    across = whole.width / 1568

    return [shrunk(folded(whole.crop(tuple(round(side * across) for side in box)), 16), height=height) for box in PADS]


def water(width, rows, seed, *, lotus=(), lit=1.0, colours=TEAL, reflections=()):
    # `lotus` = [(x, row of its foot, height)]
    values = still_water(width, rows, seed, colours, lit=lit)
    for picture, x, share in reflections:
        values = mirrored(values, picture, x, share)

    out = image(values)
    for i, (x, foot, height) in enumerate(lotus):
        pad = without_ground(pads(height)[i % 3])
        out.alpha_composite(pad, (x, max(0, foot - pad.height)))

    return out


def without_ground(pad):
    # a pad cut off the painted moat brings that water with it: only leaf, edge and flower are kept
    values = rgba(pad)
    red, blue, light = values[..., 0], values[..., 2], values[..., :3].mean(axis=2)
    leaf = (light < 98) & (blue < red + 24)
    flower = (red > 196) & (light > 150) & (red > blue + 16)
    values[~(leaf | flower)] = 0

    return image(values)
