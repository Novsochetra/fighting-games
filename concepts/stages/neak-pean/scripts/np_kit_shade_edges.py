"""The stones along a shaded kit's edges, whole ones, drawn over the wall's own field: quoins down a
side, some long and some short, a pixel or three back from the line; an underside of corbel stones that
end at uneven heights; the stone an inside corner stands on. A stone never crosses a cell's own rows,
so any cell of a side meets any other."""
import numpy as np

from np_kit_shade_bonds import lengths
from np_kit_shade_matter import calmed, noise
from np_kit_shade_stones import field, pitted, shaded

CELL, HALF = 16, 8
MARGIN = 16
# how the sixteen rows of one cell of side are cut into stones, one after the other
CUTS = ((9, 7), (16,), (6, 10), (8, 8), (11, 5), (7, 9), (16,), (5, 11))


def drawn(size, boxes, spec, seed):
    """The stones' tones and which of the kit's ramps each wears, clear where there is no stone."""
    stones = field(size, boxes, seed, spec.get('corner', (2, 4)), spec.get('warp', 0.8))
    tones = pitted(shaded(stones, spec), stones, spec.get('pits', 40), seed + 3)
    kinds = np.random.default_rng(seed + 4).choice(len(spec['mix']), len(boxes), p=spec['mix'])[stones['stone']]

    return np.where(stones['deep'] > 0, calmed(tones), np.nan), kinds, stones


def quoin_boxes(cuts, spec, which, random):
    """The boxes of a side, and the part of each that is stone or joint and never air."""
    boxes, solid, top = [], np.zeros((CELL * len(cuts), CELL + MARGIN * 2), bool), 0
    turn = int(random.integers(0, 2))
    for i, tall in enumerate(tall for cut in cuts for tall in cut):
        deep = int(random.integers(*(spec['long'] if (i + turn) % 2 or tall > 12 else spec['short'])))
        back = spec['back'] + int(random.choice((0, 0, 0, 1)))
        notch = back + int(random.integers(1, 3))
        if which == 'l':
            boxes.append((MARGIN + back, top, deep - back, tall))
            solid[top:top + tall, MARGIN + notch:MARGIN + deep] = True
        else:
            boxes.append((MARGIN + CELL - deep, top, deep - back + 1, tall))
            solid[top:top + tall, MARGIN + CELL - deep:MARGIN + CELL - notch] = True

        top += tall

    return boxes, solid


def quoins(spec, which, seed, cuts=CUTS):
    """A side, sixteen wide and a cell tall for each of `cuts`: tones and ramps."""
    random = np.random.default_rng(seed)
    boxes, solid = quoin_boxes(cuts, spec, which, random)
    light = spec['lit_side'] if which == 'l' else -spec['dark_side']
    size = (CELL + MARGIN * 2, CELL * len(cuts))
    tones, kinds, _ = drawn(size, boxes, {**spec, 'base': spec['base'] + light}, seed)
    tones = np.where(np.isnan(tones) & solid, spec['joint'], tones)

    return tones[:, MARGIN:MARGIN + CELL], kinds[:, MARGIN:MARGIN + CELL]


def foot(width, spec, seed, talls=(6, 9)):
    """Sixteen rows of underside: corbel stones along the last eight, in shade, some shorter."""
    random = np.random.default_rng(seed)
    boxes, left = [], 0
    for wide in lengths(width, (7, 15) if width > CELL else (6, 10), random):
        boxes.append((left, HALF, wide, int(random.integers(*talls)) + 1))
        left += wide

    own = {**spec, 'base': spec['base'] - spec['under']}
    tones, kinds, _ = drawn((width, CELL * 2), boxes, own, seed)
    tones, kinds = tones[:CELL].copy(), kinds[:CELL]
    gap = np.isnan(tones[HALF:HALF + 5]) & (np.arange(5)[:, None] < 5 - random.integers(0, 3, width)[None])
    tones[HALF:HALF + 5][gap] = spec['joint']

    return tones, kinds


def corner_stone(spec, at, seed):
    """The stone in an inside corner over the air, where an underside meets the side below it."""
    left = MARGIN if at[1] == 'L' else MARGIN + CELL - 8
    tones, kinds, _ = drawn((CELL + MARGIN * 2, CELL), [(left, HALF, 8, 8)], {**spec, 'base': spec['base'] - spec['under']}, seed)
    tones = tones[:, MARGIN:MARGIN + CELL]
    columns = slice(0, HALF) if at[1] == 'L' else slice(HALF, CELL)
    corner = tones[HALF:, columns]
    corner[np.isnan(corner)] = spec['joint']

    return tones, kinds[:, MARGIN:MARGIN + CELL]


def veil(alphas, colour):
    """A soft shade over a cell, given row by row or pixel by pixel."""
    alphas = np.broadcast_to(np.asarray(alphas, float), (CELL, CELL))
    out = np.zeros((CELL, CELL, 4), np.uint8)
    out[..., :3], out[..., 3] = colour, alphas.round()

    return out


def under_veil(colour):
    """The wall darkens toward its underside, in its last half cell."""
    rows = np.arange(CELL)[:, None]

    return veil(np.select([rows >= 13, rows >= 11, rows >= 9], [120, 80, 40], 0), colour)


def side_veil(which, colour, glow):
    """The wall takes a little light on its left and turns into the shade on its right."""
    across = np.arange(CELL)[None]
    if which == 'l':
        return veil(np.select([across < 4, across < 8, across < 11], [0, 34, 16], 0), glow)

    near = CELL - 1 - across

    return veil(np.select([near < 4, near < 8, near < 12, near < 15], [0, 120, 80, 40], 0), colour)


def nook(at, colour):
    """The dark where two edges meet inside a corner, in three steps."""
    y, x = np.mgrid[0:CELL, 0:CELL]
    far = np.hypot(x if at[1] == 'L' else CELL - 1 - x, y if at[0] == 'T' else CELL - 1 - y)

    return veil(np.select([far < 3, far < 5.5, far < 8], [140, 90, 45], 0), colour)


def kissed(art, colour, seed):
    """Light thrown up by the water under it: a broken line along what an underside ends on."""
    out = art.copy()
    solid = art[..., 3] == 255
    open_below = solid & ~np.vstack([solid[1:], np.ones((1, solid.shape[1]), bool)])
    along = noise((max(art.shape[1], 64), 8), (6, 8), seed)[0][:art.shape[1]] > 0.12
    out[open_below & along] = (*colour, 255)

    return out
