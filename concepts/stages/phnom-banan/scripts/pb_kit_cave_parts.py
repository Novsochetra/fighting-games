"""A kit's edges from a few drawings of its stone, so the wall, its sides, its undersides and its corners
are the same matter in the same light. `art` gives them: `side(which, rows, seed)`, whose rows are as
long as the lengths it is told, `foot(width, seed)`, both painted, and `sides`, the lengths down a side.
"""
import numpy as np

from pb_kit_cave_atlas import CELL, HALF, clear
from pb_kit_cave_matter import lay, line

ENDS = dict(run='', left='l', right='r', one='lr')
CORNERS = dict(tl=(16,), tr=(16,), bl=(5, 11), br=(6, 10))


def veil(alphas, colour):
    """A soft shade over a cell, given row by row or pixel by pixel."""
    alphas = np.broadcast_to(np.asarray(alphas, float), (CELL, CELL))
    out = clear()
    out[..., :3], out[..., 3] = colour, alphas.round()

    return out


def under_veil(colour, width, seed):
    """The wall darkens toward its underside, in its last half cell, along no ruled line."""
    down = np.arange(CELL)[:, None] + (line(width, 5, seed) * 1.6 + line(width, 15, seed + 1) * 1.4)[None]
    out = clear(CELL, width)
    out[..., :3] = colour
    out[..., 3] = np.select([down >= 13.5, down >= 11.5, down >= 9.5], [130, 85, 40], 0) * (np.arange(CELL)[:, None] >= HALF)

    return out


def side_veil(which, colour, glow):
    """The wall takes a little light on its left and turns into the shade on its right. The outer four
    pixels hold no wall, so they hold no shade."""
    across = np.arange(CELL)[None]
    if which == 'l':
        return veil(np.select([across < 4, across < 8, across < 12], [0, 40, 20], 0), glow)

    near = CELL - 1 - across
    return veil(np.select([near < 4, near < 8, near < 12, near < 15], [0, 125, 80, 40], 0), colour)


def nook(at, colour):
    """The dark where two edges meet inside a corner, in three steps."""
    y, x = np.mgrid[0:CELL, 0:CELL]
    far = np.hypot(x if at[1] == 'L' else CELL - 1 - x, y if at[0] == 'T' else CELL - 1 - y)

    return veil(np.select([far < 3, far < 5.5, far < 8], [140, 90, 45], 0), colour)


def cast(art, shade, alphas=(150, 100, 60, 30)):
    """The soft dark a pad or a slab throws on the wall under it."""
    out = art.copy()
    solid = art[..., 3] == 255
    for step, alpha in enumerate(alphas, 1):
        below = np.zeros_like(solid)
        below[CELL + step:] = solid[CELL:-step]
        out[below & (out[..., 3] == 0)] = (*shade, alpha)

    return out


def open_ends(cell, ends, steps):
    """Clears the round of an open corner at a cell's foot: `steps` pixels from its last row up."""
    out = cell.copy()
    for i, count in enumerate(steps):
        if 'l' in ends:
            out[CELL - 1 - i, :count] = 0
        if 'r' in ends:
            out[CELL - 1 - i, CELL - count:] = 0

    return out


def ledge_of(art, tops, seed):
    """Ledges a block thick: the whole of the top over what shows of the underside."""
    out = {}
    for i, (key, ends) in enumerate(ENDS.items()):
        solid = tops[key][CELL:].copy()
        solid[solid[..., 3] < 255] = 0
        under = open_ends(art['foot'](solid.shape[1], seed + i), ends, (5, 3, 2, 1, 1))
        rim = clear(CELL, solid.shape[1])
        for hand in ends:
            rim = lay(rim, open_ends(art['side'](hand, (CELL,), seed + 9), hand, (5, 3, 2, 1, 1)))
        out[key] = lay(lay(rim, under), solid)

    return out


def tuck(at, run):
    """The lower ground's top goes two or three pixels in under the wall it meets."""
    out = np.zeros_like(run)
    columns = np.arange(CELL) if at[1] == 'L' else CELL - 1 - np.arange(CELL)
    keep = columns[None] < np.where(np.arange(CELL) < 6, 4, 2)[:, None]
    out[keep] = run[keep]

    return out


def inner_of(art, tops, shade, seed):
    """Inside corners: the dark of the nook, and the end of the top or the underside that runs into it."""
    run, out = tops['run'][CELL:, CELL * 5:CELL * 6], {}
    for at in ('TL', 'TR', 'BL', 'BR'):
        end = tuck(at, run) if at[0] == 'T' else tuck(at, art['foot'](CELL, seed))
        out[at] = lay(nook(at, shade), end)

    return out


def rim_kit(art, tops, shade, glow=(250, 236, 200), seed=140):
    sides, ends = {}, {}
    for which in 'lr':
        rows = art['side'](which, art['sides'], seed + ord(which))
        sides[which] = lay(np.concatenate([side_veil(which, shade, glow)] * (len(rows) // CELL)), rows)
    for i, (name, rows) in enumerate(art.get('corners', CORNERS).items()):
        ends[name] = lay(side_veil(name[1], shade, glow), art['side'](name[1], rows, seed + 11 + i))

    feet = {key: art['foot'](tops['run'].shape[1] if key == 'run' else CELL, seed + 21 + i) for i, key in enumerate(('run', 'left', 'right'))}
    feet = {key: lay(under_veil(shade, one.shape[1], seed + 25), one) for key, one in feet.items()}

    return dict(tops=tops, sides=sides, ends=ends, feet=feet, inner=inner_of(art, tops, shade, seed + 31), ledges=ledge_of(art, tops, seed + 51))


def in_half(strip):
    """The first eight rows of a drawing in a cell of its own."""
    out = clear(CELL, strip.shape[1])
    out[:HALF] = strip[:HALF]

    return out
