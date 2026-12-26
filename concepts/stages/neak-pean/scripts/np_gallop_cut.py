"""Animals off ChatGPT's strips, put on whole pixels of their own size.

A strip's pixels are about four across and lie on no grid: each figure is cut on the grid that fits
its own edges best. A crease that crosses a pixel wins it, every pixel takes one of the animal's
sixteen inks, and one dark pixel goes round the whole again, so no magenta is left on its rim.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from np_art import grown, labelled, trimmed

STRIPS = Path(__file__).resolve().parents[1] / 'chatgpt'
PITCH = 4.02
CLEAR = -1
OUTLINE_LIGHT = 40
# a pixel is drawn where this much of it is painted, and dark where this much of that is a crease
COVER = 0.5
CREASE = 0.5
GRAIN = 4
SMALLEST = 4000
LUMA = np.array([0.299, 0.587, 0.114])


class Inks:
    """`table` is (ink, colours of the picture it stands for) each, the first the outline."""

    def __init__(self, table):
        self.colours = np.array([ink for ink, _ in table], float)
        self.sources = np.array([one for _, some in table for one in some], float)
        self.owner = np.array([ink for ink, (_, some) in enumerate(table) for _ in some])
        self.dark = np.arange(len(table)) == 0

    def of(self, rgb):
        away = np.empty((*rgb.shape[:2], len(self.sources)))
        for i, source in enumerate(self.sources):
            away[..., i] = (((rgb - source) * (0.55, 0.77, 0.5)) ** 2).sum(-1)

        return self.owner[away.argmin(-1)]


def lifted(name):
    """The strip with its magenta clear, and what is only tinted by it given back its own light."""
    rgb = np.asarray(Image.open(STRIPS / f'{name}.png').convert('RGB')).astype(int)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    clear = (red > green + 76) & (blue > green + 60) & (red + blue > 200)

    return rgb, ~clear


def figures(name):
    """Each figure's mask, left to right."""
    rgb, solid = lifted(name)
    coarse = grown(solid[::GRAIN, ::GRAIN], 1)
    labels, count = labelled(coarse)
    whole = np.repeat(np.repeat(labels, GRAIN, 0), GRAIN, 1)[: solid.shape[0], : solid.shape[1]]
    masks = [(whole == label) & solid for label in range(1, count + 1)]
    masks = [mask for mask in masks if mask.sum() > SMALLEST]
    masks.sort(key=lambda mask: np.nonzero(mask.any(0))[0].min())

    return rgb, masks


def phase_of(profile, pitch):
    """Where the edges of the picture's own pixels lie along one axis."""
    turn = (profile * np.exp(2j * np.pi * np.arange(len(profile)) / pitch)).sum()

    return (np.angle(turn) / (2 * np.pi) * pitch + 1) % pitch


def edges_of(rgb, mask):
    seen = np.where(mask[..., None], rgb, 0)
    across = np.abs(np.diff(seen, axis=1)).sum(-1).sum(0)
    down = np.abs(np.diff(seen, axis=0)).sum(-1).sum(1)

    return across.astype(float), down.astype(float)


def cell_ink(tones, inks):
    counts = np.bincount(tones, minlength=len(inks.dark))
    if counts[inks.dark].sum() >= CREASE * counts.sum():
        return 0

    return np.where(inks.dark, -1, counts).argmax()


def body_of(rgb, mask, edge):
    """What the outline goes round."""
    light = rgb @ LUMA

    return mask & ~(grown(~mask, edge) & (light < OUTLINE_LIGHT))


def gridded(rgb, mask, inks, pitch=PITCH, edge=None):
    """One figure as a grid of inks without its outline, and the picture's (x, y) of its corner."""
    across, down = edges_of(rgb, mask)
    ys, xs = np.nonzero(mask)
    left = xs.min() - pitch - (xs.min() - phase_of(across, pitch)) % pitch
    top = ys.min() - pitch - (ys.min() - phase_of(down, pitch)) % pitch
    wide, high = int((xs.max() - left) / pitch) + 2, int((ys.max() - top) / pitch) + 2

    body, tones = body_of(rgb, mask, edge or int(pitch)), inks.of(rgb.astype(float))
    grid = np.full((high, wide), CLEAR)
    for row in range(high):
        rows = cell(top, row, pitch)
        for column in range(wide):
            columns = cell(left, column, pitch)
            inside = body[rows, columns]
            if inside.size and inside.mean() >= COVER:
                grid[row, column] = cell_ink(tones[rows, columns][inside], inks)

    return grid, (left, top)


def cell(start, number, pitch):
    return slice(max(round(start + number * pitch), 0), max(round(start + (number + 1) * pitch), 0))


def without_crumbs(grid, least=6):
    out = grid.copy()
    labels, count = labelled(grid != CLEAR)
    for label in range(1, count + 1):
        if (labels == label).sum() < least:
            out[labels == label] = CLEAR

    return out


def outlined(grid, inks):
    """The grid in its colours with one dark pixel round it, a pixel wider on every side."""
    pad = np.pad(grid, 1, constant_values=CLEAR)
    solid = pad != CLEAR
    ring = np.zeros_like(solid)
    ring[1:] |= solid[:-1]
    ring[:-1] |= solid[1:]
    ring[:, 1:] |= solid[:, :-1]
    ring[:, :-1] |= solid[:, 1:]
    out = np.zeros((*pad.shape, 4), np.uint8)
    out[solid] = np.column_stack([inks.colours[pad[solid]], np.full(solid.sum(), 255)])
    out[ring & ~solid] = (*inks.colours[0], 255)

    return Image.fromarray(out)


def doubled(pixels):
    """Twice the size with its slopes kept smooth (Scale2x): no colour is made, only laid on."""
    def same(one, other):
        return (one == other).all(-1)

    pad = np.pad(pixels, ((1, 1), (1, 1), (0, 0)), mode='edge')
    here, up, down = pixels, pad[:-2, 1:-1], pad[2:, 1:-1]
    left, right = pad[1:-1, :-2], pad[1:-1, 2:]
    out = np.repeat(np.repeat(pixels, 2, 0), 2, 1)
    free = ~same(left, right) & ~same(up, down)
    corners = ((0, 0, up, left), (0, 1, up, right), (1, 0, down, left), (1, 1, down, right))
    for row, column, one, other in corners:
        out[row::2, column::2] = np.where((free & same(one, other))[..., None], one, here)

    return out


def resized(picture, inks, scale):
    """A painted animal at another size: four times as large first, then cut on the new pixels."""
    pixels = doubled(doubled(np.pad(np.asarray(picture), ((2, 2), (2, 2), (0, 0)))))
    rgb, mask = pixels[..., :3].astype(int), pixels[..., 3] > 0
    grid, _ = gridded(rgb, mask, inks, 4 / scale, edge=4)

    return trimmed(outlined(without_crumbs(grid), inks))


def cut(name, inks, scale=1):
    """Every figure of a strip: (picture, (x, y) of its corner in the picture's own pixels)."""
    rgb, masks = figures(name)
    pitch, found = PITCH / scale, []
    for mask in masks:
        grid, corner = gridded(rgb, mask, inks, pitch)
        picture = outlined(without_crumbs(grid), inks)
        found.append((picture, tuple(edge / pitch - 1 for edge in corner)))

    return found
