"""What stands on the Drowned Causeway's far water: the morning's haze before it, its wet foot, its broken
mirror image, and the light where its foot meets the lake."""
import numpy as np
from PIL import Image

from np_layers_water_kit import mix, rgb
from np_zone_causeway_calm import still_water

# the colour of the air low over the lake, where all that is far goes
AIR = '#c8d0b6'
# a mirror image is the thing's own colour gone most of the way into the water, and darker than both
MIRROR, MIRROR_SHADE = 0.45, 0.84
# how high the lake has soaked into a foot, and what that does to it
SOAKED, WET = 5, (0.56, 0.66, 0.62)


def held_runs(chance, width, shortest, longest):
    x = -int(chance.integers(0, longest))
    while x < width:
        run = int(chance.integers(shortest, longest + 1))
        if x + run > 0:
            yield max(x, 0), min(x + run, width)

        x += run


def wet_foot(piece, seed=3):
    """The last rows of a thing dark with water, and its lowest line broken: it goes on under the lake."""
    pixels = np.asarray(piece.convert('RGBA')).astype(float)
    chance = np.random.default_rng(seed + piece.width)
    for left, right in held_runs(chance, piece.width, 2, 4):
        soaked = SOAKED + int(chance.integers(-1, 2))
        pixels[-soaked:, left:right, :3] *= WET
        lost = int(chance.integers(0, 3))
        pixels[piece.height - lost:, left:right] = 0

    return Image.fromarray(pixels.round().astype(np.uint8))


def strokes(canvas, piece, x, waterline, share=0.5, depth=None, seed=3):
    """The thing upside down in still water: whole under its foot, then in level strokes, each of one
    colour, that thin out and part the deeper they lie. The water runs on through some rows."""
    pixels = np.asarray(piece.convert('RGBA')).astype(float)
    height, width = pixels.shape[:2]
    depth = min(depth or height, canvas.height - waterline)
    out = np.asarray(canvas).copy()
    chance = np.random.default_rng(seed + x * 7 + waterline)
    for down in range(depth):
        far = down / depth
        if down > 5 and (down % 5 == 0 or (far > 0.5 and down % 5 == 2) or (far > 0.75 and down % 5 == 4)):
            continue

        source = pixels[height - 1 - min(int(down * height / depth), height - 1)]
        water = still_water(waterline + down)
        shift = int(round(np.sin(down * 0.8 + x * 0.3) * min(2.2, down / 10)))
        for left, right in held_runs(chance, width, 5 + int(far * 4), 11 + int(far * 10)):
            solid = source[left:right, 3] > 0
            if solid.mean() < 0.5 or chance.random() < far * 0.45:
                continue

            mirrored = mix(water, source[left:right][solid, :3].mean(axis=0), MIRROR) * MIRROR_SHADE
            colour = mix(mirrored, water, min(0.86, share + 0.45 * far))
            start, end = max(left + x + shift, 0), min(right + x + shift, canvas.width)
            out[waterline + down, start:end] = (*colour.round(), 255)

    canvas.paste(Image.fromarray(out))


def glints(canvas, x0, x1, row, seed, colour='#d3dcc2'):
    """Light where a far shore meets the water: a few short strokes."""
    out = np.asarray(canvas).copy()
    chance = np.random.default_rng(seed)
    x = x0
    while x < x1:
        run = int(chance.choice([2, 3, 5]))
        out[row, max(x, 0):max(min(x + run, canvas.width), 0)] = (*rgb(colour).astype(int), 255)
        x += run + int(chance.integers(9, 24))

    canvas.paste(Image.fromarray(out))
