"""A stone kit's parts from one description of its stone, so the wall, the edges, the undersides and
the teeth under them are all the same matter in the same light."""
import numpy as np

from bm_kit_atlas import CELL, HALF, WALK, beside, clear, lay
from bm_kit_edges import blob, foot, side
from bm_kit_matter import paint

LEFT_ROWS = (9, 7, 6, 10)
RIGHT_ROWS = (7, 9, 10, 6)
CORNER_ROWS = dict(l=(9, 7), r=(10, 6), bl=(6, 10), br=(7, 9))


def veil(alphas, colour):
    """A soft shade, `alphas` row by row, over a whole cell."""
    out = clear()
    out[..., :3] = colour
    out[..., 3] = np.asarray(alphas, float).round()

    return out


def under_shade(colour, width=CELL):
    """The wall darkens toward its underside. It starts in the cell's lower half, as an odd course at
    the foot of a mass shows that half alone and would start on a ruled line."""
    rows = np.arange(CELL)[:, None].repeat(CELL, 1)
    cell = veil(np.select([rows >= 13, rows >= 11, rows >= 9], [130, 85, 40], 0), colour)

    return np.concatenate([cell] * (width // CELL), 1)


def nook(corner, colour, reach=7, deep=150):
    """The dark where two edges meet inside a corner, fading out in three steps."""
    y, x = np.mgrid[0:CELL, 0:CELL]
    x = x if corner[1] == 'L' else CELL - 1 - x
    y = y if corner[0] == 'T' else CELL - 1 - y
    far = np.hypot(x, y)
    alphas = np.select([far < reach * 0.45, far < reach * 0.75, far < reach], [deep, deep * 0.6, deep * 0.3], 0)

    return veil(alphas, colour)


def side_shade(which, colour, spec):
    """The wall turns from the light toward its right edge, and takes a little of it on its left. The
    outer four pixels hold no wall, so they hold no shade."""
    across = np.arange(CELL)[None].repeat(CELL, 0)
    if which == 'l':
        return veil(np.select([across < 4, across < 7, across < 10], [0, spec['glow'], spec['glow'] * 0.5], 0), spec['light'])

    near = CELL - 1 - across

    return veil(np.select([near < 4, near < 9, near < 12, near < 15], [0, 125, 80, 40], 0), colour)


def twice(cell):
    return np.concatenate([cell, cell])


def sides(stone, colours, shade, spec):
    out = {}
    for which, rows in (('l', stone.get('rows_l', LEFT_ROWS)), ('r', stone.get('rows_r', RIGHT_ROWS))):
        art = paint(side(stone, spec['seed'] + ord(which), which, rows), colours)
        out[which] = lay(twice(side_shade(which, shade, spec)), art)

    return out


def corner_stones(stone, colours, shade, spec):
    """The stones a corner stands on: a tall one at the foot, as a mason sets them."""
    out = {}
    for name, rows in stone.get('corner_rows', CORNER_ROWS).items():
        art = paint(side(stone, spec['seed'] + 7 * len(name) + ord(name[-1]), name[-1], rows), colours)
        out[name] = lay(side_shade(name[-1], shade, spec), art)

    return out


def feet(stone, colours, shade, spec):
    """The undersides: the wall darkens toward them, then a row of stones in the shade."""
    under = under_shade(shade)
    run = lay(under_shade(shade, CELL * 4), paint(foot(CELL * 4, stone, spec['seed'] + 3), colours))
    ends = {key: lay(under, paint(foot(CELL, stone, spec['seed'] + i), colours)) for i, key in enumerate(('left', 'right'), 4)}

    return {'run': run, **ends}


def tread(stone, colours, spec, width, seed):
    """Half a block of stone, eight rows, over nothing."""
    random = np.random.default_rng(seed)
    tones = np.full((HALF, width), np.nan)
    x = 0
    while x < width:
        wide = int(random.integers(*stone['wide']))
        wide = width - x if width - x - wide < stone['wide'][0] else wide
        short = int(random.choice((0, 0, 1)))
        blob(tones, (x, 1, x + wide, HALF - short), {**stone, 'base': stone['base'] - 0.3}, random, 'b')
        last = tones[HALF - 1 - short, x:x + wide]
        last[:] = np.where(np.isnan(last), np.nan, np.minimum(last, 0.8))
        x += wide

    return paint(tones, colours)


def treads(stone, colours, tops, spec):
    out = {}
    for i, key in enumerate(('run', 'left', 'right', 'one')):
        width = tops[key].shape[1]
        art = tread({**stone, 'wide': (6, 11)}, colours, spec, width, spec['seed'] + 40 + i)
        for row, count in ((0, 4), (1, 3), (2, 2), (HALF - 1, 3), (HALF - 2, 1)):
            if key in ('left', 'one'):
                art[row, :count] = 0

            if key in ('right', 'one'):
                art[row, width - count:] = 0

        cell = np.zeros((CELL, width, 4), np.uint8)
        cell[:HALF] = lay(art, tops[key][WALK:WALK + HALF])
        out[key] = cell

    return out


def inner(stone, colours, shade, spec, tucks):
    """Inside corners: the dark of the nook, and the end of whatever top or foot runs into it."""
    out = {}
    for at in ('TL', 'TR', 'BL', 'BR'):
        cell = nook(at, shade)
        if at[0] == 'T' and tucks:
            cell = lay(cell, tucks[at])

        if at[0] == 'B':
            tones = np.full((CELL, CELL), np.nan)
            box = (0, 10, 6, 16) if at == 'BL' else (10, 10, 16, 16)
            blob(tones, box, {**stone, 'base': stone['base'] - stone.get('under', 1.2)}, np.random.default_rng(spec['seed'] + 9))
            cell = lay(cell, paint(tones, colours))

        out[at] = cell

    return out


def stone_parts(stone, colours, shade, spec, tops, tucks=None):
    edges = sides(stone, colours, shade, spec)

    return dict(
        tops=tops, sides=edges, corners=corner_stones(stone, colours, shade, spec),
        feet=feet(stone, colours, shade, spec), inner=inner(stone, colours, shade, spec, tucks),
        post=beside(edges['l'][:CELL], edges['r'][:CELL]), treads=treads(stone, colours, tops, spec),
        round=spec.get('rounding', dict(top=(4, 2, 1, 1), foot=(5, 3, 2, 1, 1))),
    )
