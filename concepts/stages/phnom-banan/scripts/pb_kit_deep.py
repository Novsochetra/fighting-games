"""The Deep's kit, `pb-deep`: slate and umber rock in tipped and broken beds, lit cold along their upper
edges, a warm bed here and there; stones along the tops, some under pale guano; heavy split roofs."""
import numpy as np

from pb_kit_cave_matter import calmed, line, noise, paint, ramp, stacked
from pb_kit_cave_parts import CELL, ENDS, cast, in_half, rim_kit
from pb_kit_cave_slate import bedded, pieces, shaded
from pb_kit_deep_edges import LEDGES, WALK, foot, guano, rubble_top, side
from pb_kit_deep_fringe import hanging

SLATE = ramp('#14242b', '#1e333b', '#2c444e', '#3d5863', '#54707b', '#73909a', '#9db7bb', '#cadcd6', '#eff5e8')
UMBER = ramp('#1a2528', '#2b302e', '#403c34', '#584d3e', '#73634c', '#93805f', '#b7a47c', '#d8c9a0', '#f2e9ca')
AMBER = ramp('#1d2627', '#35322b', '#56452f', '#7b5c37', '#a27843', '#c79a58', '#e3bf7e', '#f4dfaa', '#fff4d4')
GUANO = ramp('#22312f', '#384640', '#545d4f', '#767a62', '#9a9878', '#bdb68f', '#dad2aa', '#eee8c8', '#fdfae6')
STONE = np.array([SLATE, UMBER, AMBER])
RAMPS = (SLATE, UMBER, AMBER, GUANO)
SHADE = (18, 34, 42)

RUN, WALL = 480, (512, 256)
FILL = dict(slant=-17, spread=9, thick=(4, 5, 6, 8, 11, 14, 18), lengths=(12, 48), base=2.9, own=0.42, body=0.7)
# the river, in the world's rows, which are the wall's own
RIVER = 192


def roof_shade(rows):
    """Rows 224 to 255 lie at the screen's top, over row 0: the roofs are lost in the dark up there. It
    comes in from row 204, under the view, so a wall laid a little out of step shows no line."""
    up = np.where(rows >= 224, 256 - rows, -rows)

    return np.maximum(np.clip((up + 76) / 90, 0, 1), np.clip((rows - 204) / 20, 0, 1)) * 1.5


def damp(seed):
    """How far the river has darkened the rock: up to a hand over its water, along no ruled line."""
    lap = RIVER - 3 + (line(WALL[0], 9, seed) * 2 + line(WALL[0], 60, seed + 1) * 3)[None]

    return np.interp(np.arange(WALL[1])[:, None] - lap, (-13, -2, 0, 3), (0, 0.6, 1.1, 1.4))


def wall():
    one = pieces(WALL, 26, 5)
    tones, bed = shaded(one, bedded(one, FILL), FILL, 8)
    warm = noise(WALL, (90, 80), 41) + 0.5 * np.random.default_rng(9).normal(0, 1, bed.max() + 1)[bed]
    kinds = np.where(warm > 1.25, 2, np.where(warm > 0.5, 1, 0))

    return paint(calmed(tones) - roof_shade(np.arange(WALL[1]))[:, None] - damp(51), STONE, kinds)


def stones(width, seed, ends='', deep=(9.5, 3)):
    """The stones along a top in the kit's colours: one in four is umber."""
    tones, stone = rubble_top(width, seed, ends, deep)
    # an end is seen at every step, so it stays slate: an umber stone there would be the same stone each time
    warm = np.random.default_rng(seed + 2).uniform(0, 1, stone.max() + 1) < (0 if ends else 0.27)

    return paint(tones, STONE, warm[stone] * 1)


def top(width, seed, ends=''):
    layers = [stones(width, seed, ends)] + ([] if ends else [paint(guano(width, seed + 5, 0.12), GUANO)])

    return cast(stacked(*layers), SHADE)


def tread(width, seed, ends):
    return in_half(stones(width, seed, ends, (6.4, 0.6))[WALK:])


def kit():
    wide = lambda key: RUN if key == 'run' else CELL
    tops = {key: top(wide(key), 60 + i, ends) for i, (key, ends) in enumerate(ENDS.items())}
    treads = {key: tread(wide(key), 80 + i, ends) for i, (key, ends) in enumerate(ENDS.items())}
    art = dict(
        side=lambda *asked: paint(side(*asked), SLATE), foot=lambda *asked: paint(foot(*asked), SLATE), sides=LEDGES,
        corners=dict(tl=(9, 7), tr=(6, 10), bl=(7, 9), br=(10, 6)),
    )
    rims = rim_kit(art, tops, SHADE, glow=(120, 160, 172))

    return dict(rims, treads=treads, fill=wall(), fringe=hanging(dict(stone=STONE, pale=GUANO)))
