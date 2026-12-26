"""The lake behind the dyke: a sandbar with a boat, and two drowned trees, all in the lake's own haze. The
temple's island far out is the Gallop's own picture (np_layers_water_gallop).

A layer's column is on the screen at `column - camera * parallax`.
"""
import numpy as np
from PIL import Image

from np_art import MISSION, labelled, painting, trimmed
from np_layers_water_kit import aired, mix, rgb, ripples
from np_zone_edge_bar import on_the_lake
from np_zone_edge_kit import unplummed
from np_zone_edge_mirror import DashedWater
from np_zone_edge_tone import AIR, FOAM, lake, settled

# where the lake breaks round the fallen tree, never one ruled row: (from, to, row) each
FALLEN = [(983, 998, 161), (992, 1018, 160), (1012, 1036, 161), (1024, 1042, 162)]


def broken(canvas, lines):
    """The pale line where the lake meets a thing, in strokes that step a row up and down."""
    for i, (start, end, row) in enumerate(lines):
        ripples(canvas, start, end, row, mix(rgb(FOAM), lake(row), 0.3), 11 + i, 0.6)


def mid():
    return on_the_lake(DashedWater(737, lake, FOAM, seed=2)).painted(36)


def drowned(name, wide):
    """A dead tree of the Gallop's painting, its violet shade turned to the lake's silver, far enough off to
    stand under the haze."""
    tree = trimmed(painting(str(MISSION / f'chatgpt/rework/{name}.png'), width=wide, colours=28))

    return aired(settled(unplummed(tree), (0.8, 0.84, 0.76), 0.7, roof=140), AIR, 0.4, 14)


def whole_wood(tree, smallest=24):
    """The tree without its thinnest twigs, which at this size break into loose pixels that touch by their corners."""
    pixels = np.asarray(tree).copy()
    spread = np.kron(pixels[..., 3] > 0, np.ones((2, 2), bool))
    # at twice the size with a row and a column shaved off, only what touches by a whole side still holds together
    spread[:, 1:] &= spread[:, :-1]
    spread[1:] &= spread[:-1]
    marks, count = labelled(spread)
    marks = marks[1::2, 1::2]
    small = [mark for mark in range(1, count + 1) if (marks == mark).sum() < smallest]
    pixels[np.isin(marks, small)] = 0

    return Image.fromarray(pixels)


def near():
    """One fallen tree past the landing, its foot under the water; all else is open lake."""
    water = DashedWater(1160, lake, FOAM, seed=3)
    tree = whole_wood(drowned('g-dead', 118))
    water.add(tree.crop((0, 0, tree.width, tree.height - 5)), 926, 160, foam=False)
    out = water.painted(24)
    broken(out, FALLEN)

    return out
