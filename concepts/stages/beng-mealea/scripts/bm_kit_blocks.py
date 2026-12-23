"""The edges of a wall of big cut blocks: quoins, long and short in turn, pitted as the wall is."""
import numpy as np

from bm_kit_atlas import CELL, beside, lay
from bm_kit_bricks import footing, half
from bm_kit_edges import OUTLINE
from bm_kit_masonry import pieces_field
from bm_kit_matter import calmed, paint, shaded
from bm_kit_parts import inner, side_shade


def pitted(tones, spec, seed):
    """The small holes of a worn stone: a dark pixel or two, the lower lip of each catching the light."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    out = tones.copy()
    for _ in range(spec['count']):
        x, y, wide = int(random.integers(0, width)), int(random.integers(0, height)), int(random.integers(1, 3))
        around = tones[np.ix_(np.arange(y - 2, y + 3) % height, np.arange(x - 2, x + wide + 2) % width)]
        if np.isnan(around).any() or around.min() < 1.6:
            continue

        for column in range(x, x + wide):
            out[y, column % width] -= 1.5
            out[(y + 1) % height, column % width] += 0.7

    return out


def quoins(stone, talls, seed, which):
    random = np.random.default_rng(seed)
    boxes, top, turn = [], 0, int(random.integers(0, 2))
    for i, tall in enumerate(talls):
        deep = int(random.integers(12, 15)) if (i + turn) % 2 else int(random.integers(7, 10))
        boxes.append((0 if which == 'l' else CELL - deep, top, deep, tall))
        top += tall

    lone = pieces_field((CELL, sum(talls)), boxes, random, 0.8)
    light = 0.8 if which == 'l' else -1.0
    tones = shaded(lone, {**stone, 'base': stone['base'] + light, 'broad': 0, 'faint': 1})
    tones = pitted(tones, dict(count=7), seed + 1)
    cover = np.zeros(tones.shape, bool)
    outer = 0 if which == 'l' else CELL - 1
    for left, first, wide, tall in boxes:
        cover[first:first + tall, left:left + wide] = True
        cover[(first, first + tall - 1), outer] = False
        tones[first:first + tall - 1, outer] = 6 if which == 'l' else OUTLINE

    return np.where(cover, calmed(tones), np.nan)


def block_parts(stone, colours, shade, spec, tops):
    seed = spec['seed']
    art = lambda talls, step, which: paint(quoins(stone, talls, seed + step, which), colours)
    shades = {which: side_shade(which, shade, spec) for which in 'lr'}
    tall = {'l': art((16, 9, 7), 1, 'l'), 'r': art((7, 9, 16), 2, 'r')}
    sides = {which: lay(np.concatenate([shades[which]] * 2), tall[which]) for which in 'lr'}
    ends = dict(l=(16,), r=(16,), bl=(8, 8), br=(16,))
    corners = {name: lay(shades[name[-1]], art(talls, 5 + i, name[-1])) for i, (name, talls) in enumerate(ends.items())}
    feet = {key: footing(tops[key].shape[1], stone, colours, shade, seed + i, 7) for i, key in enumerate(('run', 'left', 'right'))}
    solid = {**stone, 'under': 1.1}

    return dict(
        tops=tops, sides=sides, corners=corners, feet=feet, inner=inner(solid, colours, shade, spec, None),
        post=beside(sides['l'][:CELL], sides['r'][CELL:]),
        treads={key: half(tops[key].shape[1], stone, colours, tops, key, seed + 30 + i) for i, key in enumerate(tops)},
        round=dict(top=(1,), foot=(3, 1)),
    )
