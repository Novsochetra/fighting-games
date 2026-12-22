"""The Cave: big grey-brown boulders under a skin of cream flowstone that runs over every edge."""
import numpy as np

from pd_kit_atlas import CELL, SCREEN, WALK, lay
from pd_kit_drips import skin, spikes
from pd_kit_grass import shadow_under
from pd_kit_matter import calmed, cells, paint, ramp, shaded
from pd_kit_parts import stone_parts
from pd_kit_strewn import recoloured

ROCK = ramp('#241c19', '#3a3029', '#514539', '#6b5d4a', '#85745b', '#a08d6f', '#bda986')
WARM = ramp('#251c18', '#3c2f27', '#564437', '#715b47', '#8b7359', '#a68b6c', '#c1a784')
# buff and ochre, as flowstone is where silt runs over it; the palest is left to what a lamp stands by
CREAM = ramp('#463729', '#69533c', '#8b704e', '#a68a62', '#bba077', '#cdb68c')
SHADE = (32, 27, 29)

FILL = dict(base=2.9, joint=0.6, joint_tone=0.8, round=1.0, own=0.3, rough=0.45, broad=0.4, edge=0.6, faint=0.35)
EDGE = dict(base=3.0, joint_tone=0.8, round=1.1, own=0.25, rough=0.3, edge=0.8, deep=(6, 15), wide=(10, 17), left=1.0, right=1.0, wobble=0.24, square=2.3, sunk=0.6, bite=3, foot_talls=(4, 8), foot_edge=0.25,
            rows_l=(16, 9, 7), rows_r=(7, 9, 16), corner_rows=dict(l=(16,), r=(9, 7), bl=(7, 9), br=(16,)))
SPEC = dict(seed=52, light=(250, 236, 200), glow=22)


def uneven(width, random, wrap):
    """The skin's edge: a low wavy rim, one broad fold, and drips of every length at uneven gaps, with
    stretches of none, so no mark comes at a beat along a run."""
    x = np.arange(width) + 0.5
    long = 2.2 + np.sin(x / width * np.pi * 2 * 3 + random.uniform(0, 6)) * 0.9 + random.uniform(0, 0.8, width)
    across = np.zeros(width)
    spots = np.cumsum(random.choice((3, 5, 8, 11, 17), size=12, p=(0.18, 0.26, 0.24, 0.18, 0.14)))
    for middle, (half, reach) in zip(spots[spots < width - 1] + random.uniform(-1, 1), DRIPS):
        far = x - middle
        far = (far + width / 2) % width - width / 2 if wrap else far
        fold = reach * np.sqrt(np.maximum(0, 1 - np.abs(far / half) ** 1.4))
        across = np.where(fold > long, far / half, across)
        long = np.maximum(long, fold)

    return long, across


# (half its width, how far it runs) of each drip in turn: mostly short, a few long, one broad fold
DRIPS = [(1.4, 5), (6.5, 6), (1.2, 12), (1.6, 3), (1.1, 9), (2.0, 4), (1.2, 14), (1.5, 6), (1.3, 3), (1.2, 10), (1.6, 5),
         (1.2, 7)]


def top(width, seed, ends=''):
    return shadow_under(paint(skin(width, seed, ends, uneven), CREAM), SHADE, (140, 80, 40))


def tuck(hand):
    cell = top(CELL, 93)[WALK:]
    x = np.arange(CELL) if hand == 'l' else CELL - 1 - np.arange(CELL)
    cell[np.arange(CELL)[:, None] > 4 - x[None] * 1.7] = 0

    return cell


def kit():
    boulders = cells((SCREEN, 128), (19, 13), 12, sizes=0.45, warp=2.2)
    tones = calmed(shaded(boulders, FILL))
    fill = recoloured(paint(tones, ROCK), boulders, WARM, tones, 0.22, 3)
    tops = dict(run=top(64, 61), left=top(CELL, 62, 'l'), right=top(CELL, 63, 'r'), one=top(CELL, 64, 'lr'))
    parts = stone_parts(EDGE, ROCK, SHADE, SPEC, tops, dict(TL=tuck('l'), TR=tuck('r')))
    rock, cream = spikes((SCREEN, 32), 17)

    return dict(parts, fill=fill, fringe=lay(paint(calmed(rock), ROCK), paint(cream, CREAM)))
