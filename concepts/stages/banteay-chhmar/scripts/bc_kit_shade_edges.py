"""The stones along a shaded kit's edges, whole ones laid over the wall: quoins down a side, some long
and some short, a pixel or three back from the line; an underside of stones that end at uneven heights;
the stone an inside corner stands on. A stone never crosses a cell's own rows, so any cell meets any other."""
import numpy as np

from bc_kit_shade_lay import lengths
from bc_kit_shade_matter import calmed, noise, paint
from bc_kit_shade_stones import Stone, each, pile, shaded

CELL, HALF = 16, 8
MARGIN = 16
# how the sixteen rows of one cell of side are cut into stones, one after the other
CUTS = ((9, 7), (16,), (6, 10), (16,), (10, 6), (7, 9), (16,), (8, 8))


def quoin(box, spec, random):
    x, y, wide, tall = box

    return Stone(x + wide / 2, y + tall / 2, wide - 1, tall - 1, 0, random.uniform(*spec['quoin']), (), int(random.choice(len(spec['mix']), p=spec['mix'])),
                 random.normal(0, spec['own']), random.uniform(0.75, 1), random.uniform(0.4, 1), tuple(random.uniform(-1, 1, 4)))


def drawn(size, stones, spec, seed):
    """The stones' tones with a dark line round each, clear beyond it, and which of the ramps each wears."""
    laid = pile(size, stones, seed, spec.get('warp', 0.7), joint=1.0)
    tones = calmed(shaded(laid, spec))
    ring = laid['deep'] == -0.5

    return np.where(ring, spec['outline'], np.where(laid['deep'] > 0, tones, np.nan)), each(laid, 'kind')


def quoins(spec, which, seed, cuts=None):
    """A side, sixteen wide and a cell tall for each of `cuts`."""
    random, stones, top = np.random.default_rng(seed), [], 0
    for i, tall in enumerate(tall for cut in cuts or spec.get('cuts', CUTS) for tall in cut):
        deep = int(random.integers(*(spec['long'] if tall > 12 or i % 2 else spec['short'])))
        back = 1 + int(random.choice(spec.get('back', (0, 0, 0, 0, 1, 1, 2))))
        left = MARGIN + back if which == 'l' else MARGIN + CELL - deep
        stones.append(quoin((left, top, deep - back, tall), spec, random))
        top += tall

    light = spec['lit_side'] if which == 'l' else -spec['dark_side']
    tones, kinds = drawn((CELL + MARGIN * 2, top), stones, {**spec, 'base': spec['base'] + light}, seed)
    tones, kinds = tones[:, MARGIN:MARGIN + CELL].copy(), kinds[:, MARGIN:MARGIN + CELL]
    inner = slice(4, 7) if which == 'l' else slice(CELL - 7, CELL - 4)
    tones[:, inner] = np.where(np.isnan(tones[:, inner]), spec['outline'], tones[:, inner])

    return tones, kinds


def hem(width, spec, seed):
    """The wall's last rows over the air: its own stones go on down to a dark, uneven line, and what hangs
    from there begins on them. (Of an underside only the last eight rows are ever laid.)"""
    tones = np.full((CELL, width), np.nan)
    tones[CELL - 1] = spec['outline']
    tones[CELL - 2, noise((width, 8), (6, 8), seed)[0] > 0.1] = spec['outline'] + 0.6

    return tones


def foot(width, spec, seed, talls=(5, 9), firsts=(1, HALF - 1)):
    """Sixteen rows of underside: stones along its foot, in shade, some ending higher than others."""
    random, stones, left = np.random.default_rng(seed), [], 0
    for wide in lengths(width, spec['feet'], random) if width > CELL else [CELL]:
        first = int(random.integers(*firsts))
        stones.append(quoin((left, first, wide, HALF - 1 - first + int(random.integers(*talls))), spec, random))
        left += wide

    tones, kinds = drawn((width, CELL * 2), stones, {**spec, 'base': spec['base'] - spec['under']}, seed)

    return tones[:CELL].copy(), kinds[:CELL]


def inner_stone(spec, at, seed):
    """The stone in an inside corner over the air, where an underside meets the side below it."""
    random = np.random.default_rng(seed)
    left = MARGIN if at[1] == 'L' else MARGIN + CELL - HALF
    tones, kinds = drawn((CELL + MARGIN * 2, CELL), [quoin((left, HALF, HALF, HALF), spec, random)], {**spec, 'base': spec['base'] - spec['under']}, seed)

    return tones[:, MARGIN:MARGIN + CELL], kinds[:, MARGIN:MARGIN + CELL]


def ended(tones, ends, steps):
    """The open ends of a run cell: `steps` pixels cleared from each row, and a dark line there."""
    out = tones.copy()
    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            turned = out[:, order]
            for row, back in enumerate(steps):
                turned[row, :back] = np.nan
    return out


def veil(alphas, colour):
    """A soft shade over a cell, given row by row or pixel by pixel."""
    alphas = np.broadcast_to(np.asarray(alphas, float), (CELL, CELL))
    out = np.zeros((CELL, CELL, 4), np.uint8)
    out[..., :3], out[..., 3] = colour, alphas.round()

    return out


def under_veil(colour):
    """The wall darkens toward its underside, in its last half cell."""
    rows = np.arange(CELL)[:, None]

    return veil(np.select([rows >= 13, rows >= 10, rows >= 7, rows >= 3], [0, 120, 80, 40], 0), colour)


def side_veil(which, colour, glow):
    """The wall takes a little light on its left and turns into the shade on its right."""
    across = np.arange(CELL)[None]
    if which == 'l':
        return veil(np.select([across < 4, across < 8, across < 12], [0, 30, 14], 0), glow)

    near = CELL - 1 - across
    return veil(np.select([near < 4, near < 8, near < 12, near < 15], [0, 110, 76, 36], 0), colour)


def nook(at, colour):
    """The dark where two edges meet inside a corner, in three steps."""
    y, x = np.mgrid[0:CELL, 0:CELL]
    far = np.hypot(x if at[1] == 'L' else CELL - 1 - x, y if at[0] == 'T' else CELL - 1 - y)

    return veil(np.select([far < 3, far < 5.5, far < 8], [140, 90, 45], 0), colour)


def kissed(tones, tone, seed, much=0.12):
    """Light thrown up from below: a broken paler line along what an underside ends on."""
    out = tones.copy()
    solid = ~np.isnan(tones)
    open_below = solid & ~np.vstack([solid[1:], np.ones((1, solid.shape[1]), bool)])
    along = noise((max(tones.shape[1], 64), 8), (6, 8), seed)[0][:tones.shape[1]] > much
    above = np.vstack([open_below[1:], np.zeros((1, solid.shape[1]), bool)])
    out[above & along & solid] = tone

    return out


def art_of(drawing, ramps):
    tones, kinds = drawing

    return paint(tones, ramps, kinds)
