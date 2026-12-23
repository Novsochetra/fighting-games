"""Pictures laid on a layer, held to the art's rules, and written where the game reads them."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from bm_light import emerald, purple
from bm_pieces import WEIGHTS, labelled

GAME = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets'
BACKDROPS = GAME / 'backdrops/beng-mealea'
# pictures the game never asks for, but others are made of, under the same names
SPARE = Path(__file__).resolve().parents[1] / 'sheets/spare'
DARKEST = 16
# a stray pixel or two is not worth a stop
FEW = 0.003


def home_of(path):
    """Where a picture lies: with the spare ones if it is there already, else in the game."""
    spare = SPARE / (GAME / path).relative_to(GAME)

    return spare if spare.exists() else GAME / path


def drawn_as(pattern):
    """Every picture of a name, the game's and the spare ones."""
    found = [path for home in (GAME, SPARE) for path in home.glob(pattern)]

    return sorted(found, key=lambda path: path.name)


def laid(width, items, height=216):
    """(picture, x, foot) each on a clear strip, its last painted row on the row `foot`."""
    out = Image.new('RGBA', (width, height))
    for picture, x, foot in items:
        out.alpha_composite(picture, (x, max(0, foot + 1 - picture.height)), (0, max(0, picture.height - foot - 1)))

    return out


def sliced_edges(image, allow=()):
    """What a strip's own edge cuts: (box, sides) of every solid part that touches a side of it."""
    solid = np.asarray(image.convert('RGBA'))[..., 3] > 0
    labels, count = labelled(solid)
    found = []
    for label in range(1, count + 1):
        ys, xs = np.nonzero(labels == label)
        box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        touching = dict(left=box[0] == 0, top=box[1] == 0, right=box[2] == image.width, bottom=box[3] == image.height)
        sides = [side for side, touches in touching.items() if touches and side not in allow]
        if sides and len(ys) > 12:
            found.append((box, sides))

    return found


def problems_of(image, most, soft=False):
    pixels = np.asarray(image.convert('RGBA'))
    solid = pixels[pixels[..., 3] > 0][:, :3].astype(float)
    if not len(solid):
        return ['nothing painted']

    colours = len(np.unique(solid, axis=0))
    found = [
        (purple(solid).mean() > FEW, 'purple or pink'),
        (emerald(solid).mean() > FEW, "the hero's green"),
        (not soft and not set(np.unique(pixels[..., 3])) <= {0, 255}, 'half clear pixels'),
        (not soft and colours > most, f'{colours} colours, more than {most}'),
        (not soft and (solid @ WEIGHTS < DARKEST).mean() > FEW, 'black'),
    ]

    return [text for bad, text in found if bad]


def save(image, path, most=32, soft=False):
    """Into the game's assets (or the spare ones), or raises. `path` is `backdrops/beng-mealea/...` or `sprites/...`;
    `most` is 32 for layers and plates, 16 for sprites; `soft` is for light and mist."""
    if found := problems_of(image, most, soft):
        raise ValueError(f'{path}: {", ".join(found)}')

    out = home_of(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    image.save(out, optimize=True)

    return out


def sheet(pictures, out, scale=3, across=8, back=(70, 74, 84)):
    """A contact sheet to look at. `pictures` are pictures, or (name, picture)."""
    named = [each if isinstance(each, tuple) else ('', each) for each in pictures]
    wide = max(image.width for _, image in named) * scale + 12
    tall = max(image.height for _, image in named) * scale + 24
    rows = (len(named) + across - 1) // across
    canvas = Image.new('RGBA', (wide * min(across, len(named)), tall * rows), (*back, 255))
    draw = ImageDraw.Draw(canvas)
    for i, (name, image) in enumerate(named):
        x, y = i % across * wide + 6, i // across * tall + 18
        big = image.convert('RGBA').resize((image.width * scale, image.height * scale), Image.Resampling.NEAREST)
        canvas.alpha_composite(big, (x, y))
        draw.text((x, y - 14), f'{name} {image.width}x{image.height}', fill=(235, 235, 235))

    canvas.convert('RGB').save(out)

    return out
