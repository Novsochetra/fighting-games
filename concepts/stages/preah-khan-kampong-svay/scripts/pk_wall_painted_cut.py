"""Cuts whole things out of ChatGPT's paintings of the Outer Wall and lays them on the zone. Nothing here makes a pixel:
it cuts, moves, mirrors, and repeats a painted row.

A piece is an RGBA array whose alpha is 0 or 255. Columns are those of the screen with the camera at 3918 (offset 330 of the
zone), rows are the screen's.
"""
from functools import cache
from pathlib import Path

import numpy as np
from PIL import Image

PAINTINGS = Path(__file__).resolve().parent.parent / 'chatgpt' / 'rework'
LUMA = np.array([0.299, 0.587, 0.114])
# the screen as it is lit, the plain wall, and the sheets of single pieces; the raiders' wood is the first scene's
SCENE, FACE, EDGES, THINGS = 'wall-scene-d', 'wall-face-2', 'wall-edges-3', 'wall-things-2'
WORKS, ROPED = 'wall-scene-c', 'wall-things'
# the two ends: each as it is lit, and the sheets of its things
LEFT_SCENE, LEFT_THINGS = 'wall-scene-left', 'wall-things-left'
GATE_SCENE, GATE_RUIN, GATE_THINGS, GATE_ROOF = 'gate-scene', 'gate-ruin', 'gate-things', 'gate-roof'
# a sheet's first column, and its size: a little past both ends of what is painted anew, offsets -166 to 1254 of the zone
FIRST, WIDE, HIGH = -496, 1420, 232
# how far from a tinted rim a clean pixel is looked for
REACH = 4


@cache
def painting(name):
    """One painted pixel is a clean square of four by four."""
    return np.array(Image.open(PAINTINGS / f'{name}.png').convert('RGB'))[2::4, 2::4].astype(float)


def mended(name):
    """A piece that was cut by these scripts once and then mended by hand, pixel by pixel, in Pixelize."""
    return np.array(Image.open(PAINTINGS / 'mended' / f'{name}.png').convert('RGBA')).astype(float)


def cut(source, box, keep=None):
    """`source`: a painting's name, or any other picture's own pixels."""
    x0, y0, x1, y1 = box
    art = (painting(source) if isinstance(source, str) else source)[y0:y1, x0:x1].copy()
    solid = np.ones(art.shape[:2], bool) if keep is None else keep(art)

    return np.dstack([art, solid * 255.0])


def keyed(source, box):
    """Off the magenta: the key goes, and a rim pixel it has tinted takes the nearest clean one."""
    x0, y0, x1, y1 = box
    high, wide = (painting(source) if isinstance(source, str) else source).shape[:2]
    left, top = min(x0, REACH), min(y0, REACH)
    art = cut(source, (x0 - left, y0 - top, min(x1 + REACH, wide), min(y1 + REACH, high)))
    pink = np.minimum(art[..., 0], art[..., 2]) - art[..., 1]
    solid, clean = pink < 26, (pink < 1) & (art[..., 2] < 0.9 * art[..., 1])
    steps = range(-REACH, REACH + 1)
    near = sorted(((x, y) for x in steps for y in steps), key=lambda step: step[0] ** 2 + step[1] ** 2)
    todo, out = solid & ~clean, art.copy()
    for x, y in near[1:]:
        found = np.roll(clean, (y, x), (0, 1)) & todo
        out[found, :3] = np.roll(art, (y, x), (0, 1))[found, :3]
        todo &= ~found
    out[..., 3] = (solid & ~todo) * 255.0

    return out[top:top + y1 - y0, left:left + x1 - x0]


def solid(piece):
    return piece[..., 3] > 0


def flip(piece):
    return piece[:, ::-1]


def beside(*pieces):
    return np.concatenate(pieces, 1)


def under(*pieces):
    return np.concatenate(pieces, 0)


def longer(piece, height):
    """A pole of another length from the same painted rows."""
    return piece[np.arange(height) * piece.shape[0] // height]


def there_and_back(length, wanted):
    """Painted rows or columns over and over, turned over each time, so no seam shows."""
    return np.resize(np.r_[0:length, length - 2:0:-1], wanted)


def solid_rows(mask):
    """Every row whole from its first to its last painted pixel: a pole has no holes."""
    after = np.logical_or.accumulate(mask, 1)

    return after & np.logical_or.accumulate(mask[:, ::-1], 1)[:, ::-1]


def sheet():
    return np.zeros((HIGH, WIDE, 4))


def lay_on(on, piece, left, row):
    height, width = piece.shape[:2]
    x0, y0, x1, y1 = max(left, 0), max(row, 0), min(left + width, on.shape[1]), min(row + height, on.shape[0])
    if x1 > x0 and y1 > y0:
        part = piece[y0 - row:y1 - row, x0 - left:x1 - left]
        on[y0:y1, x0:x1][solid(part)] = part[solid(part)]

    return on


def lay(on, piece, column, row):
    return lay_on(on, piece, column - FIRST, row)
