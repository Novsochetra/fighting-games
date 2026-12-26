"""What the layers of the Four Pools, the Conduit and the Island share: canvases, pieces set on a
foot row, haze, colour ramps by light, mirrored water, and the ragged cuts that hide a picture's edge.
"""
import numpy as np
from PIL import Image

from np_art import save
from np_fit import folded, shrunk, toward

TALL = 216


def canvas(width, height=TALL):
    return Image.new('RGBA', (width, height))


def put(base, piece, x, foot):
    """Left edge at x, lowest row on `foot - 1`; rows above the canvas are cut."""
    top = foot - piece.height
    base.alpha_composite(piece, (max(x, 0), max(top, 0)), (max(-x, 0), max(-top, 0)))

    return base


def flipped(piece):
    return piece.transpose(Image.FLIP_LEFT_RIGHT)


def hazed(piece, colour, share):
    return toward(piece, colour, share)


def smaller(piece, height):
    return shrunk(folded(piece, 24), height=height)


def pixels(picture):
    return np.asarray(picture.convert('RGBA')).copy()


def image(values):
    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA')


def light_of(rgb):
    return rgb[..., :3] @ np.array([0.3, 0.59, 0.11])


def ramped(picture, stops, where=True):
    """Every painted pixel (of `where`, a mask) takes the colour of the last stop its light reaches."""
    values = pixels(picture)
    light = light_of(values.astype(float))
    out = values.copy()
    for level, colour in stops:
        out[(light >= level) & (values[..., 3] > 0) & where, :3] = colour

    return image(out)


def noise(length, step, seed):
    """A smooth random walk from 0 to 1, the same on every run."""
    rng = np.random.default_rng(seed)
    knots = rng.random(length // step + 3)

    return np.interp(np.arange(length) / step, np.arange(len(knots)), knots)


def banded(size, stops, seed=1, wobble=5):
    """A vertical run of colours, its band edges wavy so no ruled line is seen."""
    width, height = size
    rows = np.array([row for row, _ in stops], float)
    colours = np.array([colour for _, colour in stops], float)
    waves = np.stack([noise(width, 23, seed + i) for i in range(2)])
    at = np.arange(height)[:, None] + (waves[0] - 0.5)[None] * wobble * 2 + (waves[1] - 0.5)[None] * wobble
    values = np.stack([np.interp(at, rows, colours[:, channel]) for channel in range(3)], axis=-1)
    stepped = np.round(values / 6) * 6

    return image(np.dstack([stepped, np.full((height, width), 255)]))


def mirrored(piece, strength):
    """The piece upside down as still water shows it: fainter, its rows nudged sideways."""
    values = pixels(piece.transpose(Image.FLIP_TOP_BOTTOM))
    height = values.shape[0]
    for y in range(height):
        values[y] = np.roll(values[y], (0, 1, 0, -1)[(y // 2) % 4], axis=0)
        fade = 0 if y % 5 == 4 else strength * (1 - 0.6 * y / height)
        values[y, :, 3] = (values[y, :, 3] > 0) * int(255 * fade)

    return image(values)


def leaves(size, colours, seed, density=1.0):
    """A clump of small leaves in three tones, lit from the upper left."""
    width, height = size
    rng = np.random.default_rng(seed)
    out = np.zeros((height, width, 4), np.uint8)
    for _ in range(int(width * height / 9 * density)):
        x = rng.normal(width / 2, width / 4.4)
        y = rng.normal(height * 0.6, height / 4)
        if ((x - width / 2) / (width / 2)) ** 2 + ((y - height / 2) / (height / 2)) ** 2 > 0.95:
            continue

        lit = (1 - y / height) * 2.2 + (0.5 - x / width) + rng.normal(0, 0.45)
        tone = int(np.clip(lit, 0, 2))
        rows = slice(max(int(y) - 1, 0), min(int(y) + 1, height))
        out[rows, max(int(x) - 1, 0):min(int(x) + 2, width)] = (*colours[tone], 255)

    return image(out)


def written(layers):
    for name, picture in layers.items():
        save(picture, f'{name}.png')
        print(name, picture.size)
