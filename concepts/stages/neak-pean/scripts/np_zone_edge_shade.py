"""The one sun's work on the road of Baray's Edge, up at the left: the long shadows it throws over the turf to
the lower right, the shade under decks and roofs, and what stands over the
water given back by it in broken strokes.
"""
from functools import partial

import numpy as np
from PIL import Image

from np_art import BACKDROPS
from np_kit_tones import noise

# the turf's own hue far down, with a little olive in it: laid thin over straw it only darkens it
SHADE = (42, 38, 16)
# how far the blades reach into the shade or stand out of it
BLADES = [0, 0, 1, 2, 2, 3, 4, 5]
# at both ends it goes over into the sun by a step this wide, half as dark
STEP = 8


def bladed(width, height):
    """A level patch whose upper and lower edges follow the grass, two to five rows a blade."""
    rows, columns = np.mgrid[:height, :width]
    ends = np.minimum(columns, width - 1 - columns)
    chance = np.random.default_rng(width)
    over, under = (np.rint(chance.choice(BLADES, width) * height / 15) for _ in range(2))
    short = np.clip(4 - ends // 2, 0, height // 4)

    return (rows >= over[None] + short) & (rows < height - under[None] - short)


def cast(width, height=11, alpha=116):
    """A shadow lying on the turf from the foot of what throws it, ragged as the grass is."""
    rows, columns = np.mgrid[:height, :width]
    ends = np.minimum(columns, width - 1 - columns) + rows * 5 % 4
    out = np.zeros((height, width, 4), np.uint8)
    out[bladed(width, height)] = (*SHADE, alpha)
    out[(out[..., 3] > 0) & (ends < STEP), 3] = alpha // 2

    return Image.fromarray(out)


def dappled(width, height=14, seed=2, alpha=104):
    """What a crown lets through and what it does not: lumps of shade laid level on the turf, thick in the
    middle, with spots of the sun in them, parting toward both ends."""
    ys, xs = np.mgrid[:height, :width]
    lumps = noise((width, 64), (7, 2.4), seed)[:height] + 0.5 * noise((width, 64), (4, 2), seed + 1)[:height]
    across = np.abs(xs - width / 2) / (width / 2)
    down = np.abs(ys - height * 0.55) / (height * 0.55)
    held = lumps > -0.42 + 1.3 * across ** 2 + 1.5 * down ** 3
    out = np.zeros((height, width, 4), np.uint8)
    out[held] = (*SHADE, alpha)
    rim = held & ~(np.roll(held, 1, 1) & np.roll(held, -1, 1))
    out[rim, 3] = alpha * 2 // 3

    return Image.fromarray(out)


ROWS = 19


def mirror(name, stretch, frame, seed=1):
    """A thing over the lake turned on its head in ROWS rows, cooler, and cut to level strokes that part
    more the nearer they lie."""
    source = np.asarray(Image.open(BACKDROPS / f'{name}.png').convert('RGBA'))
    height, width = source.shape[:2]
    out = np.zeros((ROWS, width + 12, 4), np.uint8)
    chance = np.random.default_rng(seed)
    wave = chance.uniform(0, 6.3, ROWS)
    for row in range(ROWS):
        line = source[height - 1 - min(int(row * stretch), height - 1)]
        share = row / ROWS
        columns = np.arange(width)
        kept = (line[:, 3] > 0) & (np.sin(columns * 0.42 + wave[row] * 3 + frame * 1.05) > -1.0 + 1.35 * share)
        if row % 5 == 4:
            kept &= False

        aside = 6 + int(round((1 + 3 * share) * np.sin(wave[row] + frame * np.pi / 3)))
        colour = line[:, :3] * 0.6 + np.array((62, 122, 116)) * 0.4
        out[row, columns[kept] + aside, :3] = np.clip(colour[kept], 0, 255)
        out[row, columns[kept] + aside, 3] = int(178 - 96 * share)

    return Image.fromarray(out)


MIRRORS = {'hut': ('decks/npEdgeHut96', 4.6), 'pillars': ('decks/npEdgeSluice128', 4.8)}

PICTURES = {
    'dress/ed-cast-small': partial(cast, 26, 9),
    'dress/ed-cast-deck': partial(cast, 98, 15, 122),
    'dress/ed-cast-tree': partial(dappled, 148),
    'dress/ed-cast-palm': partial(dappled, 66, 12, 6),
    **{f'dress/ed-mirror-{name}-{i}': partial(mirror, source, stretch, i)
       for name, (source, stretch) in MIRRORS.items() for i in range(6)},
}
