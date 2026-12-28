"""What the lake-side scenery shares (Dry Baray, Long Causeway, Moat): colours by name, flat tones that
meet in level strokes and never in a checkerboard, haze, and the broken mirror under what stands in water.
"""
import numpy as np
from PIL import Image

from bc_fit import folded, toward

TALL = 216
LIGHT = np.array([0.3, 0.59, 0.11])


def rgb(value):
    return np.array([int(value[i:i + 2], 16) for i in (1, 3, 5)], float)


def blank(width, height=TALL):
    return Image.new('RGBA', (width, height))


def ramp(stops, count):
    """`count` flat tones, straight between the hex `stops`."""
    marks = np.array([rgb(stop) for stop in stops])
    at = np.linspace(0, len(stops) - 1, count)

    return np.stack([np.interp(at, np.arange(len(stops)), marks[:, i]) for i in range(3)], axis=1)


def strokes(shape, seed, shortest=3, longest=14, grow=None):
    """A chance from 0 to 1 that stays the same along level runs; `grow(row)` makes the runs longer to
    the front of a plain or a lake."""
    chance = np.random.default_rng(seed)
    height, width = shape
    out = np.zeros(shape)
    for row in range(height):
        share = grow(row) if grow else 1
        x = -int(chance.integers(0, longest))
        while x < width:
            run = max(2, int(chance.integers(shortest, longest + 1) * share))
            out[row, max(x, 0):max(x + run, 0)] = chance.random()
            x += run

    return out


def toned(field, tones):
    """A field of 0 to 1 as the flat tone each of its values falls in."""
    index = np.clip((field * len(tones)).astype(int), 0, len(tones) - 1)

    return tones[index]


def solid(pixels):
    values = np.clip(pixels, 0, 255).round().astype(np.uint8)

    return Image.fromarray(np.dstack([values, np.full(values.shape[:2], 255, np.uint8)]))


def aired(piece, air, share, colours=16):
    """A far thing: `share` of the way into the air's colour, on few colours again."""
    return folded(toward(piece, rgb(air), share), colours)


def relit(piece, stops, count=8):
    """Every painted pixel takes the tone of its own brightness out of a new ramp, darkest first, so a
    painting's drawing stays and its colours are the zone's."""
    pixels = np.asarray(piece.convert('RGBA')).copy()
    seen = pixels[..., 3] > 0
    light = pixels[..., :3] @ LIGHT
    low, high = np.quantile(light[seen], [0.02, 0.98])
    pixels[..., :3] = toned(np.clip((light - low) / max(high - low, 1), 0, 0.999), ramp(stops, count))
    pixels[~seen] = 0

    return Image.fromarray(pixels)


def mirrored(piece):
    return piece.transpose(Image.FLIP_LEFT_RIGHT)


def sunk(piece, rows):
    """A thing without its lowest rows: the ground strip a painting stands it on."""
    return piece.crop((0, 0, piece.width, piece.height - rows))


def stand(canvas, piece, x, foot):
    """`piece` with its lowest row on row `foot`; what is over the picture's top or sides is left out."""
    top = foot + 1 - piece.height
    left, up = max(0, -x), max(0, -top)
    if left < piece.width:
        canvas.alpha_composite(piece, (max(0, x), max(0, top)), (left, up))

    return canvas


def mirror(canvas, piece, x, water, look):
    """The broken image of `piece` in still water from row `water` down: level strokes of it that thin
    out to nothing `deep` rows below, each row pushed a little, its colours part of the way to the water's."""
    deep, colour, share = look['deep'], rgb(look['water']), look.get('share', 0.45)
    source = np.asarray(piece)
    out = np.asarray(canvas).copy()
    chance = strokes((deep, piece.width), look['seed'], 3, 11)
    push = np.random.default_rng(look['seed'] + 1).integers(-1, 2, deep)

    for i in range(deep):
        row = piece.height - 1 - int(i * look.get('squash', 1.0))
        if row < 0 or water + i >= canvas.height:
            break

        line = source[row]
        kept = (line[:, 3] > 0) & (chance[i] > 0.12 + 0.86 * (i / deep) ** 1.3)
        for column in np.nonzero(kept)[0]:
            at = x + column + (push[i] if i > 2 else 0)
            if 0 <= at < canvas.width:
                out[water + i, at] = (*(line[column, :3] * (1 - share) + colour * share).round(), 255)

    return Image.fromarray(out)


def shoreline(canvas, x0, x1, row, colour, seed, dense=0.5):
    """The broken bright line where a thing meets the water."""
    out = np.asarray(canvas).copy()
    lit = strokes((1, max(1, x1 - x0)), seed, 2, 7)[0] < dense
    for i in np.nonzero(lit)[0]:
        if 0 <= x0 + i < canvas.width:
            out[row, x0 + i] = (*rgb(colour).astype(int), 255)

    return Image.fromarray(out)


def shade(canvas, x, row, size, colour):
    """Flat shade on the ground, thrown away from the sun: long level strokes to the lower right."""
    long, deep = size
    out = np.asarray(canvas).copy()
    for i in range(deep):
        left, right = x + i * 3, x + int(long * (1 - 0.7 * abs(i / max(1, deep - 1) - 0.35))) + i * 3
        line = out[row + i, max(0, left):right]
        line[:] = (*rgb(colour).astype(int), 255)

    return Image.fromarray(out)


def few(picture, colours=32):
    return folded(picture, colours)


__all__ = ['TALL', 'aired', 'blank', 'few', 'mirror', 'mirrored', 'ramp', 'relit', 'rgb', 'shade', 'shoreline',
           'solid', 'stand', 'strokes', 'sunk', 'toned']
