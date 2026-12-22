"""The Tower's Court: big pitted laterite blocks under a sandstone kerb, a gold-lit slab over a row
of lotus petals."""
import numpy as np

from pd_kit_atlas import CELL, SCREEN, WALK, lay, stacked
from pd_kit_blocks import block_parts, pitted
from pd_kit_fringe import hung
from pd_kit_grass import shadow_under
from pd_kit_masonry import courses
from pd_kit_matter import calmed, noise, paint, ramp, shaded
from pd_kit_roots import creepers, threads
from pd_kit_strewn import recoloured

LATERITE = ramp('#2b1719', '#46231f', '#612f26', '#7c3e2e', '#965038', '#af6747', '#c98660')
WARM = ramp('#2e1a17', '#4a2820', '#663627', '#824630', '#9c5a3b', '#b4714a', '#cd8f64')
SAND = ramp('#40373a', '#645755', '#8c7b68', '#b39c76', '#d6b97f', '#f3d58c', '#ffeeb4')
MOSS = ramp('#2a2c18', '#434822', '#61672f', '#80833e', '#a3a052')
ROOT = ramp('#3f2720', '#5f3e2e', '#7e5a40')
SHADE = (40, 21, 26)
TALLS = (11, 13, 12, 12)

FILL = dict(base=3.0, joint=0.5, joint_tone=0.7, round=0.5, own=0.4, rough=0.75, broad=0.35, edge=0.8, faint=0.35, grain=(3, 2))
HANG = dict(FILL, base=3.2, round=0.95, stone=(8, 6), warp=1.4, sizes=0.35, least=8, fall=1.6, shade=0.2, outline=0.6, blunt=1.7,
            teeth=[(28, (19, 28), (8, 13)), (28, (13, 19), (6, 10)), (17, (9, 12), (4, 7))])
SPEC = dict(seed=92, light=(255, 214, 130), glow=48)

# one petal, 8 wide: a round-headed leaf with a raised rim, lit on the upper left; 0 is the gap
PETAL = np.array([
    [0, 0, 5, 5.4, 5, 4, 0, 0],
    [0, 5.2, 4.4, 4, 4, 4, 3, 0],
    [5.2, 4.2, 3.4, 3.2, 3.2, 3, 3, 2],
    [5, 3.8, 3.2, 4, 3.8, 3, 2.4, 1.8],
    [4.8, 3.4, 3.2, 4, 3.2, 3, 2, 1.2],
    [4, 3, 3, 3, 2.8, 2.2, 1.8, 1],
    [0, 2.6, 2, 2, 1.8, 1.6, 1, 0],
])
SLAB = np.array([6, 5.3, 4.4, 3.1])


def kerb(width, seed):
    """A lit slab (4 rows), a dark groove, petals (7) and the fillet they stand on (1). Its upper
    eight rows, all a ledge 16 thick or a step of 8 can show, are the slab and the petals' heads."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    worn = np.maximum(0, noise((64, 8), (7, 8), seed)[0][:width] - 0.4)
    out[WALK:WALK + 4] = SLAB[:, None] + random.normal(0, 0.2, (4, width)) - worn * np.array([2.2, 1.6, 0.8, 0.2])[:, None]
    out[WALK + 4:WALK + 12] = 0.3
    for left in range(0, width, 8):
        petal = PETAL + random.normal(0, 0.12, PETAL.shape) + random.choice((0, 0, -0.4, 0.2))
        out[WALK + 5:WALK + 12, left:left + 8] = np.where(PETAL > 0, petal, 0.3)
    out[WALK + 12] = 3.3 + random.normal(0, 0.3, width)

    # the slab's stones: a joint every so often, over the gap between two petals
    for joint in random.choice(np.arange(2, width // 8), width // 32, replace=False) * 8 - 1 if width > CELL else ():
        out[WALK + 1:WALK + 4, joint] = 1.6

    return out


def turned(tones, ends):
    """The kerb's own ends: rounded off, gold on the left, in shade on the right."""
    if 'l' in ends:
        tones[WALK + 1:WALK + 12, 0] = np.maximum(tones[WALK + 1:WALK + 12, 0], 5)
        tones[(WALK, WALK + 12), 0] = np.nan
    if 'r' in ends:
        tones[WALK + 1:WALK + 12, -2] -= 1
        tones[WALK + 1:WALK + 12, -1] = 0.4
        tones[(WALK, WALK + 12), -1] = np.nan

    return tones


def moss(width, seed):
    """A little of it, low on the slab and in the groove."""
    out = np.full((32, width), np.nan)
    thick = noise((64, 8), (8, 8), seed)[0][:width]
    ragged = np.random.default_rng(seed).integers(-1, 3, width)
    for x in np.flatnonzero(thick > 0.4):
        rows = np.arange(WALK - int(thick[x] > 0.62), WALK + max(1, int(thick[x] * 5) + ragged[x]))
        out[rows, x] = 3.6 - (rows - rows[0]) * 0.55 + ragged[x] * 0.15

    return out


def top(width, seed, ends=''):
    stone = paint(turned(kerb(width, seed), ends), SAND)

    return shadow_under(lay(stone, paint(moss(width, seed + 9), MOSS)), SHADE, (150, 95, 45))


def fringe():
    stones = calmed(hung((SCREEN, 28), HANG, 25))
    roots = threads(stones, dict(apart=18, long=(3, 9), tone=2, fades=1.4), 8)

    vines = creepers((SCREEN, 28), dict(tone=3.6, at=((55, 13), (118, 21), (123, 12), (236, 16), (341, 11))), 3)

    return stacked(paint(roots, ROOT), paint(stones, LATERITE), paint(vines, MOSS))


def kit():
    field = courses((SCREEN, 96), TALLS, (17, 29), 33, start=8, worn=0.8)
    tones = calmed(pitted(shaded(field, FILL), dict(count=630), 7))
    fill = recoloured(paint(tones, LATERITE), field, WARM, tones, 0.25, 5)
    tops = dict(run=top(64, 101), left=top(CELL, 102, 'l'), right=top(CELL, 103, 'r'), one=top(CELL, 104, 'lr'))

    return dict(block_parts(FILL, LATERITE, SHADE, SPEC, tops), fill=fill, fringe=fringe())
