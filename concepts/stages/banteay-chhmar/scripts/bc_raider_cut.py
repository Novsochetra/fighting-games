"""The two raiders' poses, cut from ChatGPT's strips in ../chatgpt/ and shrunk to the game's
size with their lines kept, as Phnom Da shrank its river raiders (pd_raider_cut.py)."""
from pathlib import Path

import numpy as np
from PIL import Image

from bc_key import cleared
from bc_pieces import grown

STRIPS = Path(__file__).resolve().parents[1] / 'chatgpt'
OUTLINE = (10, 8, 12)
RIM = 3
OUTLINE_LIGHT = 28
CLEAR = -1


def picture(name):
    """A strip on clear ground, without the cyan rim light the painter laid on every right edge."""
    pixels = np.asarray(cleared(Image.open(STRIPS / f'{name}.png'))).copy()
    red, green, blue = (pixels[..., channel].astype(int) for channel in range(3))
    cyan = (pixels[..., 3] > 0) & (green > 110) & (blue > 110) & (green > red + 45) & (blue > red + 45)
    for shift in range(1, 16):
        source = np.roll(pixels, shift, 1)
        take = cyan & ~np.roll(cyan, shift, 1) & (source[..., 3] > 0)
        pixels[take] = source[take]
        cyan = cyan & ~take
    pixels[cyan] = (*OUTLINE, 255)

    return pixels


def inside_outline(figure):
    """What the outline goes round: its own dark rim is left off, to be laid again one pixel wide."""
    solid = figure[..., 3] > 0
    light = figure[..., :3] @ np.array([0.299, 0.587, 0.114])

    return solid & ~(grown(~solid, RIM + 1) & (light < OUTLINE_LIGHT))


def cell_ink(tones, inks, crease):
    """A pixel's ink: the one most of it has, or its darkest if a crease runs across it."""
    counts = np.bincount(tones, minlength=len(inks.dark))
    if counts[inks.dark].sum() >= crease * counts.sum():
        return np.where(inks.dark, counts, -1).argmax()

    return (counts * inks.loud).argmax()


def shrunk(figure, spot, step, inks, crease=0.55, cover=0.5):
    """The figure with every `step` painted pixels made one, as a grid of inks, CLEAR where nothing
    is; with it, where in the grid the canvas's `spot` (x, floor) lies."""
    body = inside_outline(figure)
    rows, columns = np.nonzero(figure[..., 3])
    left, top = columns.min(), rows.min()
    right, bottom = columns.max() + 1, rows.max() + 1
    ahead = int(np.ceil((spot[0] - left) / step)) + 1
    up = int(np.ceil((spot[1] - top) / step)) + 1
    wide = ahead + int(np.ceil((right - spot[0]) / step)) + 1
    below = max(int(np.ceil((bottom - spot[1]) / step)) + 1, 1)
    index = inks.of(figure[top:bottom, left:right, :3])
    grid = np.full((up + below, wide), CLEAR)
    for y in range(up + below):
        foot = spot[1] - RIM + (y - up + 1) * step
        low, high = max(int(round(foot - step)), top), min(int(round(foot)), bottom)
        if high <= low:
            continue
        for x in range(wide):
            edge = spot[0] + (x - ahead) * step
            start, end = max(int(round(edge)), left), min(int(round(edge + step)), right)
            if end <= start:
                continue
            inside = body[low:high, start:end]
            if inside.sum() >= cover * step * step:
                tones = index[low - top:high - top, start - left:end - left][inside]
                grid[y, x] = cell_ink(tones, inks, crease)

    return grid, (ahead, up)


def painted(grid, inks):
    """The grid in its colours, with one dark pixel round everything; corners are left open as the
    other raiders' are. A pixel wider and higher on every side than the grid."""
    pad = np.pad(grid, 1, constant_values=CLEAR)
    solid = pad != CLEAR
    beside = np.zeros_like(solid)
    beside[1:] |= solid[:-1]
    beside[:-1] |= solid[1:]
    beside[:, 1:] |= solid[:, :-1]
    beside[:, :-1] |= solid[:, 1:]
    out = np.zeros((*pad.shape, 4), np.uint8)
    out[solid] = np.column_stack([inks.colours[pad[solid]].astype(int), np.full(solid.sum(), 255)])
    out[beside & ~solid] = (*OUTLINE, 255)

    return Image.fromarray(out)
