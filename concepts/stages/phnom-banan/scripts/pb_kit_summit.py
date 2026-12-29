"""The Five Towers' kit, `pb-summit`: a terrace of grey sandstone slabs over a worn band of lotus petals,
laterite courses under it, grass and small ferns in its joints, roots and slipped stones beneath."""
import numpy as np

from pb_kit_cave_matter import calmed, noise, paint, ramp, stacked
from pb_kit_cave_parts import CELL, ENDS, cast, in_half, rim_kit
from pb_kit_summit_edge import WALK, edge, quoins, undersides
from pb_kit_summit_fringe import hanging
from pb_kit_summit_green import MOSS, ROOT, fern, moss, tuft
from pb_kit_summit_wall import edges_of, laid, pitted, worn

LATERITE = ramp('#1c2e34', '#30383a', '#4f423b', '#744c3a', '#955c40', '#b2764e', '#cf9860', '#ecc47e', '#fde8b0')
SAND = ramp('#1b2f36', '#2f4144', '#4b5651', '#6d6c5e', '#918970', '#b3a47e', '#d4bc88', '#f1d38c', '#ffe9b0')
STONE = np.array([LATERITE, SAND])
RAMPS = (LATERITE, SAND, MOSS, ROOT)
SHADE = (24, 42, 48)

RUN, WALL = 480, (512, 256)
QUOINS = (11, 15, 9, 18, 12, 8, 16, 10, 13, 16)
# (middle, blades, height) of the tufts along a run, and (middle, fronds, length) of its ferns
TUFTS = ((19, 5, 6), (24, 3, 4), (87, 7, 8), (139, 3, 3), (182, 4, 5), (246, 6, 7), (252, 4, 4), (301, 3, 3), (355, 5, 6), (418, 8, 8), (426, 4, 5), (463, 3, 4))
FERNS = ((57, (-0.9, -0.4, 0.5, 1), 8), (214, (-1, 0.6), 7), (327, (-0.7, 0.3, 0.9), 9), (391, (-1, -0.5, 0.7), 7))


def wall():
    stone = laid(WALL, 17)
    edges = edges_of(stone)
    tones, joint = worn(stone, edges, 23)
    # a stone is laterite or sandstone as a whole, by where its middle lies
    size = np.maximum(np.bincount(stone.ravel()), 1)
    grey = np.bincount(stone.ravel(), noise(WALL, (120, 34), 46).ravel()) / size + np.random.default_rng(4).normal(0, 0.24, len(size))
    sand = (grey > 0.32)[stone]
    tones = calmed(pitted(tones, joint, ~sand, 41))

    return stacked(paint(tones, STONE, sand * 1), paint(moss(WALL, joint, edges['up'], 51), MOSS))


def growth(width):
    """The grass and the ferns that stand in a run's joints, over the walk line."""
    random, tones = np.random.default_rng(77), np.full((32, width), np.nan)
    for x, fronds, long in FERNS:
        fern(tones, x, WALK, fronds, long, random)
    for x, blades, tall in TUFTS:
        tuft(tones, x, WALK, blades, tall, random)

    return tones


def top(width, seed, ends=''):
    layers = [paint(edge(width, seed, ends), SAND)] + ([] if ends else [paint(growth(width), MOSS)])

    return cast(stacked(*layers), SHADE)


def tread(width, seed, ends):
    """A thin ledge is the slab alone, with the first of the band under it."""
    tones = edge(width, seed, ends)
    tones[WALK + 6], tones[WALK + 7] = 4.6 + noise((max(width, 32), 8), (9, 8), seed)[0, :width] * 0.7, 1.6

    return in_half(paint(tones, SAND)[WALK:])


def kit():
    wide = lambda key: RUN if key == 'run' else CELL
    tops = {key: top(wide(key), 60 + i, ends) for i, (key, ends) in enumerate(ENDS.items())}
    treads = {key: tread(wide(key), 80 + i, ends) for i, (key, ends) in enumerate(ENDS.items())}

    def side(*asked):
        tones, kinds = quoins(*asked)
        return paint(tones, STONE, kinds)

    art = dict(side=side, foot=lambda *asked: paint(undersides(*asked), LATERITE), sides=QUOINS)

    return dict(rim_kit(art, tops, SHADE, glow=(240, 196, 120)), treads=treads, fill=wall(), fringe=hanging(STONE))
