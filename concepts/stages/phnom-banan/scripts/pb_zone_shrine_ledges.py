"""Cuts of the pale cavern's ledges and columns, joined and worn: what the ways over the Shrine Cave's
road, its kerb and its columns are made of."""
import numpy as np
from PIL import Image

from pb_fit import onto, palette_of
from pb_layers_cave_kit import mirrored, read
from pb_layers_day_kit import mix, rgb
from pb_zone_shrine_hollow import teeth
from pb_zone_shrine_rim import teal_shade

PALE, COLUMNS = ('cavern-pale', 418), ('columns', 543)
# the rows over the walk row: crumbs and the light on the lip
OVER = 2
# (columns, lip row) of the cavern's two broad ledges
SHORT, LONG = ((270, 303), 134), ((333, 396), 103)


def pale():
    return np.asarray(read(*PALE, colours=48)).copy()


def is_back(values):
    red, green = values[..., 0].astype(int), values[..., 1].astype(int)

    return (green > red + 2) & (values[..., 3] > 0)


def column(box, turned=False):
    """A part of a column in the ledges' own colours, its slate shade gone over to teal."""
    values = np.asarray(read(*COLUMNS, keyed=True, colours=40).crop(box)).copy()
    stone = Image.fromarray(pale()[95:200, 270:400], 'RGBA')
    piece = onto(Image.fromarray(teal_shade(values), 'RGBA'), palette_of([stone], 28))

    return mirrored(piece) if turned else piece


def ledge(span, lip, rows):
    """A cut of the cavern's ledges, its lip made one level line."""
    values = pale()[lip - OVER:lip + rows, span[0]:span[1]]
    values[:OVER] = 0
    for i in range(values.shape[1]):
        bright = values[OVER:OVER + 7, i, :3].astype(int).sum(axis=1)
        first = int(np.argmax(bright > 610)) if (bright > 610).any() else 0
        values[OVER:OVER + first, i] = values[OVER + first, i]

    values[OVER + 1][is_back(values[OVER + 1])] = (*rgb('#f0d9a0'), 255)
    values[OVER][is_back(values[OVER])] = (*rgb('#fdf3cf'), 255)

    return values


def crumbs(values, seed):
    chance = np.random.default_rng(seed)
    at = 3
    while at < values.shape[1] - 6:
        wide = int(chance.integers(2, 6))
        values[OVER - 1, at:at + wide] = values[OVER, at:at + wide]
        at += wide + int(chance.integers(5, 15))

    return values


def slab(spans, limits, seed):
    """The ledges' lip and curtains only, each column ending where `limits` says, in points."""
    values = np.concatenate([ledge(span, lip, 40) for span, lip in spans], axis=1)
    back = is_back(values)
    back[:OVER + 6] = False
    values[back] = 0
    ends = np.asarray(limits) + teeth(len(limits), seed, 9)
    for i, end in enumerate(ends):
        solid = np.nonzero(values[:end, i, 3])[0]
        values[end:, i] = 0
        for depth, row in enumerate(solid[::-1][:3]):
            shade = rgb('#5f6f63') if depth == 0 else values[row, i, :3].astype(float) * 0.86
            values[row, i, :3] = np.asarray(shade).round().astype(np.uint8)

    return Image.fromarray(crumbs(values, seed), 'RGBA')


def bow(wide, ends, middle):
    # the underside of an arch: deep at its two ends, high in the middle
    across = np.abs(np.linspace(-1, 1, wide))

    return np.round(middle + (ends - middle) * across ** 3).astype(int)


def chipped(picture, seed):
    """Neither end of a way over is ruled: they are worn, more so under the lip."""
    values = np.asarray(picture).copy()
    chance = np.random.default_rng(seed)
    bites = [1, 1]
    for row in range(OVER, values.shape[0]):
        bites = [int(np.clip(bite + chance.choice([-1, 0, 0, 1]), 0, 3)) for bite in bites]
        values[row, :bites[0]] = 0
        values[row, values.shape[1] - bites[1]:] = 0
        edge = values.shape[1] - bites[1] - 1
        if values[row, edge, 3]:
            values[row, edge, :3] = mix(values[row, edge, :3].astype(float), rgb('#7d8a72'), 0.45).round()

    values[:OVER, [0, 1, -2, -1]] = 0

    return Image.fromarray(values, 'RGBA')
