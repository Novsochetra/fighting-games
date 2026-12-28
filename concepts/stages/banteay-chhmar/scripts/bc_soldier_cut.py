"""The wall soldiers' poses, cut from ChatGPT's pictures and put onto the game's pixels as grids of
tones: 0 the crease, 6 the edge toward the light. A grid has no outline yet; its `spot` is the cell
the picture's own spot (the column his feet stand round, the floor's row) falls into.

The pictures' pixels lie on no grid, so a pose is made smaller here by whole tones: what lies inside
its outline decides which cells are body, a crease that crosses a cell wins it, nothing is averaged.
"""
from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw

from bc_art import MISSION, cleared, grown, labelled

CLEAR = -1
# luminance where one tone ends and the next begins
TONES = (26, 48, 82, 118, 158, 200)
CREASE = 0
# the pictures' own outline: this many of their pixels thick, none of it lighter than this
RIM = 4
RIM_LIGHT = 30
LIGHT = np.array([0.299, 0.587, 0.114])


@dataclass
class Grid:
    """`tones` with the cell (`ahead`, `up`) on the figure's spot: rows above `up` stand on the floor."""

    tones: np.ndarray
    ahead: int
    up: int


@lru_cache(maxsize=8)
def picture(name):
    return np.asarray(cleared(Image.open(MISSION / f'chatgpt/{name}.png'))).copy()


def masked(name, polygon=None, box=None, less=()):
    """A picture with only what lies in `polygon` (or `box`: left, top, right, bottom), and in none of `less`."""
    pixels = picture(name)
    high, wide = pixels.shape[:2]
    mask = Image.new('1', (wide, high))
    draw = ImageDraw.Draw(mask)
    if polygon:
        draw.polygon(polygon, fill=1)
    else:
        draw.rectangle((box[0], box[1], box[2] - 1, box[3] - 1), fill=1)

    for hole in less:
        draw.polygon(hole, fill=0)

    out = pixels.copy()
    out[~np.asarray(mask)] = 0

    return out


def turned(pixels, degrees, middle):
    """Turned to the left by `degrees` round `middle`, before it is shrunk, so nothing is smeared."""
    return np.asarray(Image.fromarray(pixels).rotate(degrees, Image.NEAREST, center=middle))


def body_of(pixels):
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ LIGHT

    return solid & ~(grown(~solid, RIM) & (light < RIM_LIGHT)), light


def tone_of(tones, crease=0.42):
    counts = np.bincount(tones, minlength=len(TONES) + 1)
    if counts[:2].sum() >= crease * counts.sum():
        return counts[:2].argmax()

    return counts.argmax()


def shrunk(pixels, spot, step, cover=0.5, below=0):
    """Every `step` pixels one cell. `below` cells are kept under the floor."""
    rows, columns = np.nonzero(pixels[..., 3])
    if not len(rows):
        return Grid(np.full((1, 1), CLEAR), 0, 1)

    left, right, top = columns.min(), columns.max() + 1, rows.min()
    ahead = int(np.ceil((spot[0] - left) / step)) + 1
    up = max(int(np.ceil((spot[1] - top) / step)) + 1, 1)
    wide = ahead + int(np.ceil((right - spot[0]) / step)) + 1
    body, light = body_of(pixels)
    index = np.digitize(light, TONES)
    out = np.full((up + below, max(wide, 1)), CLEAR)

    for y in range(up + below):
        foot = spot[1] - RIM + 1 + (y - up + 1) * step
        band = slice(max(round(foot - step), 0), max(round(foot), 0))
        for x in range(out.shape[1]):
            edge = spot[0] + (x - ahead) * step
            run = slice(max(round(edge), 0), max(round(edge + step), 0))
            inside = body[band, run]
            if inside.sum() >= cover * step * step:
                out[y, x] = tone_of(index[band, run][inside])

    return Grid(out, ahead, up)


def without_crumbs(grid, least=6):
    """No loose bits: what a shrink leaves beside the figure."""
    labels, count = labelled(grid.tones != CLEAR)
    tones = grid.tones.copy()
    for label in range(1, count + 1):
        if (labels == label).sum() < least:
            tones[labels == label] = CLEAR

    return Grid(tones, grid.ahead, grid.up)
