"""An image in still water as broken level strokes of the water's own two jades, never a column of
the thing's colours: what stands on the Edge's lake, and the wisps of mist over it.
"""
import numpy as np
from PIL import Image

from np_fit import folded
from np_layers_water_kit import LIGHT, blank, mix, rgb, ripples

PALE = rgb('#c3ccac')
MIST = (196, 194, 160)


def dashes(canvas, piece, x, line, water, *, deep=None, seed=1, keep=0.45, light=165, shade=0.24):
    """Every other row of the thing upside down, in short runs that thin out with depth."""
    pixels = np.asarray(piece.convert('RGBA'))
    out = np.asarray(canvas).copy()
    chance = np.random.default_rng(seed * 131 + x)
    deep = min(deep or round(pixels.shape[0] * 0.42), 30, canvas.height - line)
    for down in range(1, deep, 2):
        row = pixels[max(pixels.shape[0] - 1 - down, 0)]
        solid = np.flatnonzero(row[:, 3] > 0)
        shown = strokes(chance, pixels.shape[1] + 2, keep * (1 - 0.55 * down / deep), 3 + down // 5)
        solid = solid[shown[solid]]
        columns = solid + x + int(round(np.sin(down * 0.8 + x) * min(2, down / 9)))
        inside = (columns >= 0) & (columns < canvas.width)
        base = water(line + down)
        dark, pale = mix(base, rgb('#1f5f63'), shade), mix(base, PALE, 0.5)
        tones = np.where((row[solid[inside], :3] @ LIGHT > light)[:, None], pale, dark)
        out[line + down, columns[inside], :3] = tones.round()
        out[line + down, columns[inside], 3] = 255

    canvas.paste(Image.fromarray(out))


def strokes(chance, width, share, longest):
    shown = np.zeros(width, bool)
    x = 0
    while x < width:
        run = int(chance.integers(2, longest + 3))
        if chance.random() < share + 0.2:
            shown[x:x + run] = True

        x += run + int(chance.integers(1, 4))

    return shown


class DashedWater:
    """One layer of things standing in the lake, their images laid first as strokes."""

    def __init__(self, width, water, foam, seed=1):
        self.canvas, self.water, self.foam, self.seed = blank(width), water, rgb(foam), seed
        self.things = []

    def add(self, piece, x, waterline, share=0.5, foam=True):
        self.things.append((waterline, x, piece, foam))

        return self

    def painted(self, colours=32):
        ordered = sorted(self.things, key=lambda thing: thing[0])
        for line, x, piece, _ in ordered:
            dashes(self.canvas, piece, x, line, self.water, seed=self.seed)

        for i, (line, x, piece, foam) in enumerate(ordered):
            self.canvas.alpha_composite(piece, (max(x, 0), line - piece.height), (max(-x, 0), 0))
            if foam:
                ripples(self.canvas, x - 3, x + piece.width + 3, line, self.foam, self.seed * 97 + i, 0.4)

        return folded(self.canvas, colours)


def haze(width=768):
    """Lens-shaped wisps of the morning's mist, three on the far water and two larger ones nearer, each of its own length, thin at its ends."""
    out = np.zeros((216, width, 4), np.uint8)
    for left, row, long, tall in [(30, 98, 190, 6), (330, 104, 120, 4), (520, 96, 160, 5), (110, 116, 270, 7), (470, 123, 230, 6)]:
        for down in range(tall):
            share = 1 - abs(down - (tall - 1) / 2) / (tall / 2 + 0.6)
            half = int(long * share ** 0.6 / 2)
            middle = left + long // 2 + (down - tall // 2) * 5
            out[row + down, middle - half:middle + half] = (*MIST, int(44 + 50 * share))
            for end in (middle - half - 7, middle + half + 3):
                out[row + down, end:end + 4] = (*MIST, 44)

    return Image.fromarray(out)
