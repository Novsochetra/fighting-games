"""The Conduit's kit, `np-drain`: wet brown laterite, stones of every size fitted together, lit along
their upper left and deep jade on their lower right; worn paving on top with a wet shine; corbel stones,
flowstone, thin roots and drops under every roof."""
import numpy as np

from np_kit_shade_atlas import CELL, SCREEN
from np_kit_shade_bonds import rubble
from np_kit_shade_edges import kissed
from np_kit_shade_growth import waterline
from np_kit_shade_matter import LIGHT, calmed, noise, paint, ramp, stacked
from np_kit_shade_parts import stone_kit
from np_kit_shade_stones import cracked, field, pitted, shaded
from np_kit_shade_tops import ENDS, cast, ledges, patches, slabs, upper_half

BROWN = ramp('#143437', '#214744', '#443d2d', '#62442e', '#7f5131', '#9b6437', '#b98246', '#d9aa66', '#f3dca4')
OCHRE = ramp('#143437', '#214744', '#42402f', '#5c4834', '#735538', '#8d6d42', '#aa8955', '#cbab76', '#ecdcb0')
RUST = ramp('#143437', '#214744', '#483a2c', '#66402c', '#824a2d', '#9e5a34', '#bb7742', '#dca061', '#f2d49c')
STONE = np.array([BROWN, OCHRE, RUST])
MOSS = ramp('#1c403c', '#2c5145', '#46654a', '#6b8052', '#97a062', '#c0bf82')
WET = ramp('#5f9d92', '#a9d6c4', '#e6f5de')
LIME = ramp('#2c4f49', '#4c6a5b', '#77876b', '#a3a57f', '#c8c59b', '#e8e4bf')
ROOT = ramp('#33443a', '#5a5a42', '#84785a', '#ab9d78')
RAMPS = (BROWN, OCHRE, RUST, MOSS, WET, LIME, ROOT)
SHADE = (20, 52, 55)

FILL = dict(base=4.0, joint=0.6, shy=0.35, mix=(0.64, 0.13, 0.23))
EDGE = dict(FILL, seed=140, shy=0.8, joint=0.7, glow=(246, 214, 150), back=0, long=(12, 16), short=(7, 11), lit_side=0.7,
            dark_side=0.8, under=0.5, pits=60, broad=0, edge=2.6, corner=(1.4, 3))
SLAB = dict(EDGE, base=5.0, corner=(2, 3), edge=2.4, round=0.9, pits=70)
GREEN = ((23, 5, 4), (30, 3, 7), (88, 3, 3), (131, 7, 5), (142, 3, 8), (205, 4, 4), (268, 3, 6), (274, 5, 3), (333, 6, 5))


# where the Conduit's water stands, in the world's rows, which are the wall's own
WATER = 174


def roof_shade(rows):
    """The wall is laid in the world's own rows and is as tall as 256 of them, so each of its rows is
    always at one height of the screen: rows 224 to 255 lie at its top, and the roofs fall into shade
    up there, their lower rims left in the light."""
    up = np.where(rows >= 224, 256 - rows, -rows)

    return np.clip((up + 62) / 80, 0, 1) * 1.7


def wall():
    size = (SCREEN, 256)
    stones = field(size, rubble(size, 3), 7)
    tones = calmed(cracked(pitted(shaded(stones, FILL), stones, 1000, 3), stones, 0.25, 4))
    tones = tones - roof_shade(np.arange(256))[:, None] * np.where(tones > 1.5, 1, 0.3)
    kinds = np.random.default_rng(1).choice(3, stones['count'], p=FILL['mix'])[stones['stone']]
    moss = damp(stones, size, 6), waterline(tones, stones, WATER, 8)
    layers = [paint(tones, STONE, kinds), paint(shine(stones, 0.16, 5), WET), *(paint(one, MOSS) for one in moss)]

    return stacked(*layers)


def shine(stones, share, seed):
    """Water on the stones: a short glint along the upper left of one in a few."""
    wet = np.random.default_rng(seed).random(stones['count'])[stones['stone']] < share
    lit = stones['faces'] @ LIGHT
    along = noise(stones['deep'].shape[::-1], (5, 4), seed) > 0.05

    return np.where(wet & along & (lit > 0.75) & (np.abs(stones['deep'] - 1.6) < 0.5), 1.0, np.nan)


def damp(stones, size, seed):
    """Moss in the joints, only in some stretches of the wall, and on the ledges stones make there."""
    where = noise(size, (54, 40), seed) + 0.5 * noise(size, (6, 5), seed + 1)
    near = (stones['deep'] < 1.2) & (stones['faces'] @ LIGHT > -0.4)

    return np.where(near & (where > 0.66), 1.0 + where + noise(size, (3, 2), seed + 2) * 1.2, np.nan)


def puddles(tones, seed):
    """Water lying on the slabs: pale runs along the walk line, a second row under their middle."""
    width = tones.shape[1]
    where = noise((max(width, 64), 8), (17, 8), seed)[0][:width]
    out = np.full(tones.shape, np.nan)
    out[CELL, where > 0.34] = 1.0
    out[CELL, where > 0.6] = 2.0
    out[CELL + 1, where > 0.66] = 0.0
    out[np.isnan(tones)] = np.nan

    return out


def top(width, seed, ends='', green=()):
    tones, kinds = slabs(width, SLAB, seed, ends)
    wet = puddles(tones, seed + 2) if width > CELL else np.full(tones.shape, np.nan)

    return cast(stacked(paint(tones, STONE, kinds), paint(wet, WET), paint(patches(width, green, seed + 1), MOSS)), SHADE)


def tread(width, seed, ends):
    tones, kinds = slabs(width, SLAB, seed, ends, (8, 10))

    return upper_half(paint(tones, STONE, kinds)[CELL:])


def kit():
    tops = {key: top(CELL if ends else SCREEN, 201 + i, ends, () if ends else GREEN) for i, (key, ends) in enumerate(ENDS.items())}
    tucks = {at: tuck(at, tops['run'][CELL:, CELL * 5:CELL * 6]) for at in ('TL', 'TR')}
    parts = stone_kit(EDGE, STONE, SHADE, tops, tucks)
    treads = {key: tread(CELL if ends else SCREEN, 221 + i, ends) for i, (key, ends) in enumerate(ENDS.items())}

    return dict(
        parts, treads=lit_under(treads, 60), feet=lit_under(parts['feet'], 70),
        ledges=lit_under(ledges(tops, EDGE, STONE), 80), fill=wall(),
    )


def lit_under(cells, seed):
    return {key: kissed(art, WET[0], seed + i) for i, (key, art) in enumerate(cells.items())}


def tuck(at, run):
    """The lower ground's paving goes two or three pixels in under the wall it meets."""
    out = np.zeros_like(run)
    columns = np.arange(CELL) if at[1] == 'L' else CELL - 1 - np.arange(CELL)
    keep = columns[None] < np.where(np.arange(CELL) < 6, 3, 2)[:, None]
    out[keep] = run[keep]

    return out
