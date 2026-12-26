"""Things standing in the lake: each stands on a thin pale waterline over its own image, which is laid in
level strokes, longer and further apart the deeper they lie."""
import numpy as np
from PIL import Image

from np_fit import folded
from np_layers_water_kit import blank, mix, rgb

# how much further down the water the image reaches than the thing is tall
STRETCH = 1.2


def strokes(chance, width, deep):
    """Which columns of a row show, `deep` from 0 at the waterline to 1 at the image's end."""
    shown = np.zeros(width, bool)
    x = -int(chance.integers(0, 6))
    while x < width:
        run = int(chance.integers(3, 8 + 10 * deep))
        if chance.random() < 1 - 0.72 * deep:
            shown[max(0, x):x + run] = True

        x += run + int(chance.integers(0, 2 + 5 * deep))

    return shown


def reflect(canvas, piece, x, waterline, water, share=0.5, depth=None):
    """The thing upside down in the water under it, mixed into the water's colour, more of it with
    every row. Paint every reflection before any thing."""
    pixels = np.asarray(piece.convert('RGBA'))
    height, width = pixels.shape[:2]
    depth = min(depth or round(height * STRETCH), canvas.height - waterline)
    out = np.asarray(canvas).copy()
    chance = np.random.default_rng((x % 9973) * 31 + waterline)
    for down in range(depth):
        deep = down / depth
        # from half way down whole rows are left to the lake
        if deep > 0.4 and chance.random() < deep * 0.55:
            continue

        row = pixels[height - 1 - min(int(down / STRETCH), height - 1)]
        shown = (row[:, 3] > 0) & (strokes(chance, width, deep) | (down < 2))
        solid = np.flatnonzero(shown)
        columns = solid + x + int(round(np.sin(down * 0.9 + x * 0.3) * min(1.6, down / 14)))
        keep = (columns >= 0) & (columns < canvas.width)
        colour = mix(row[solid[keep], :3].astype(float), water(waterline + down) * 0.88, min(0.9, share + 0.4 * deep))
        out[waterline + down, columns[keep], :3] = colour.round()
        out[waterline + down, columns[keep], 3] = 255

    canvas.paste(Image.fromarray(out))


def waterline(canvas, piece, x, row, colour, seed):
    """The thin pale line a thing stands on: whole under it but for a nick here and there, and a few
    loose dashes beyond its ends."""
    foot = np.asarray(piece.convert('RGBA'))[-2:, :, 3].max(axis=0) > 0
    wet = np.zeros(canvas.width + 64, bool)
    for column in np.flatnonzero(foot):
        wet[max(0, column + x - 1):max(0, column + x + 2)] = True

    chance = np.random.default_rng(seed)
    for _ in range(int(foot.sum()) // 18):
        nick = max(0, x + int(chance.integers(0, piece.width)))
        wet[nick:nick + 2] = False

    for end in (x - int(chance.integers(6, 12)), x + piece.width + int(chance.integers(3, 8))):
        wet[max(0, end):max(0, end + int(chance.integers(3, 7)))] = True

    out = np.asarray(canvas).copy()
    columns = np.flatnonzero(wet[:canvas.width])
    under = out[row, columns]
    light = np.where(under[:, 3:] > 0, mix(under[:, :3].astype(float), colour, 0.72), colour)
    out[row, columns] = np.column_stack([light.round(), np.full(len(columns), 255)])
    canvas.paste(Image.fromarray(out))


class Water:
    """One layer of things standing in the lake: `add` them in any order, `painted` draws every
    reflection, then every thing from the farthest to the nearest, then its waterline."""

    def __init__(self, width, water, foam, seed=1):
        self.canvas = blank(width)
        self.water = water
        self.foam = rgb(foam)
        self.things = []
        self.seed = seed

    def add(self, piece, x, waterline, share=0.5, foam=True, deep=None):
        self.things.append((waterline, x, piece, share, foam, deep))

        return self

    def painted(self, colours=32):
        ordered = sorted(self.things, key=lambda thing: thing[0])
        for row, x, piece, share, _, deep in ordered:
            if share is not None:
                reflect(self.canvas, piece, x, row, self.water, share, deep)

        for i, (row, x, piece, _, foam, _) in enumerate(ordered):
            self.canvas.alpha_composite(piece, (max(x, 0), row - piece.height), (max(-x, 0), 0))
            if foam:
                waterline(self.canvas, piece, x, row, self.foam, self.seed * 97 + i)

        return folded(self.canvas, colours)
