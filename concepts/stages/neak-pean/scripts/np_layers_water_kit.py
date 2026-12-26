"""What the lake scenery of Neak Pean's first three zones shares: colour ramps down the water,
haze, lotus, and the seeded chance that keeps a rerun the same. What stands on a waterline over its
broken image is `np_layers_water_mirror.py`'s.
"""
import numpy as np
from PIL import Image

from np_fit import folded, toward

TALL = 216
LIGHT = np.array([0.3, 0.59, 0.11])


def rgb(value):
    return np.array([int(value[i:i + 2], 16) for i in (1, 3, 5)], float)


def ramp(stops):
    """Row -> colour, straight between the (row, '#rrggbb') stops."""
    rows = np.array([row for row, _ in stops], float)
    colours = np.array([rgb(colour) for _, colour in stops])

    return lambda row: np.array([np.interp(row, rows, colours[:, i]) for i in range(3)])


def blank(width, height=TALL):
    return Image.new('RGBA', (width, height))


def mix(colour, other, share):
    return colour * (1 - share) + other * share


def aired(piece, air, share, colours=24):
    """A far thing: `share` of the way into the air's colour, on few colours again."""
    return folded(toward(piece, rgb(air), share), colours)


def relit(picture, ramp_colours):
    """Every painted pixel takes the ramp colour of its own brightness, darkest first."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ LIGHT
    edges = np.quantile(light[solid], np.linspace(0, 1, len(ramp_colours) + 1)[1:-1])
    pixels[..., :3] = np.array([rgb(colour) for colour in ramp_colours])[np.digitize(light, edges)]
    pixels[~solid] = 0

    return Image.fromarray(pixels)


def mirrored(picture):
    return picture.transpose(Image.FLIP_LEFT_RIGHT)


def ripples(canvas, x0, x1, row, colour, seed, dense=0.55):
    """A broken light line where something meets the water."""
    chance = np.random.default_rng(seed)
    out = np.asarray(canvas).copy()
    x = x0
    while x < x1:
        run = int(chance.integers(2, 7))
        if chance.random() < dense:
            out[row, max(x, 0):max(min(x + run, x1, canvas.width), 0)] = (*colour.astype(int), 255)

        x += run + int(chance.integers(1, 3))

    canvas.paste(Image.fromarray(out))


def lilies(lake, air, groups, seed=5):
    """Lotus leaves in loose rafts, bigger to the front, a flower or a standing bud here and
    there; `groups` are (column, waterline, how many)."""
    from np_layers_water_things import clumps, lily

    chance = np.random.default_rng(seed)
    bud = clumps()[4]
    for x, row, count in groups:
        wide = 14 + (row - 130) // 3
        for i in range(count):
            at = x + i * (wide - 4) + int(chance.integers(-3, 4))
            down = row + int(chance.integers(-3, 4))
            kind = 1 if chance.random() < 0.2 else 0
            lake.add(aired(lily(kind, wide + int(chance.integers(-3, 4))), air, 0.08, 10), at, down, 0.5, foam=False)

            if chance.random() < 0.12:
                lake.add(bud.crop((0, 0, bud.width, 14)), at + 5, down - 2, 0.4, foam=False)
