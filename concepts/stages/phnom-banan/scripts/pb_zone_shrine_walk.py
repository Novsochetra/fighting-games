"""What is made and worn on the cliff of the plank walk: the ledge half way, the timber and the chain
that hold the walk, and the cream crust on the mouth's steps."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_layers_day_cliff import BLUE_SHADE, FROM, rock
from pb_layers_day_kit import mix, rgb
from pb_zone_shrine_hollow import teeth
from pb_zone_shrine_wood import binding, chain, prop, spike, timber

WALK = 184
# the mouth's steps: (from block, to block, rise)
FLOOR = [(1, 6, 64), (6, 7, 48), (7, 8, 24)]
# (from, to, top row) of the ledge between the two runs of planks
LEDGE = (-137, -103, 112)


def rock_ledge(out):
    """The ledge between the two runs of planks: a tongue of the same flutes that stands out, its lip in
    the sun, its under side torn in points."""
    first, last, top = LEDGE
    source = np.asarray(rock())
    points = teeth(last - first, 23, 13)
    for offset in range(first, last):
        side = min(offset - first, (last - 1 - offset) * 2)
        depth = round(6 + min(side, 12)) + points[offset - first]
        for row in range(top + (offset * 5 % 7 == 0), top + depth):
            colour = source[96 + row - top, 196 + offset - first, :3].astype(float)
            share = (row - top) / depth
            if row <= top + 1:
                colour = rgb('#fff3cf') if row == top else mix(colour, rgb('#fff0c8'), 0.5)
            elif share > 0.55:
                colour = mix(colour, rgb('#5d7f80'), 0.42 if share < 0.8 else 0.66)

            out[row, offset - FROM] = (*np.clip(colour, 0, 255).astype(np.uint8), 255)

        for row in range(top + depth, top + depth + 6):
            spot = out[row, offset - FROM]
            if spot[3]:
                spot[:3] = mix(spot[:3].astype(float), rgb(BLUE_SHADE), 0.55).astype(np.uint8)


def walk_timber(out):
    """What stays in the rock when the planks go: a pole on two struts over the gap, posts in notches,
    and the hand chain on its spikes."""
    at = lambda offset: offset - FROM
    timber(out, (at(-256), 148), (at(-216), 119), 5)
    timber(out, (at(-137), 152), (at(-178), 119), 5)
    timber(out, (at(-258), 114), (at(-136), 116), 5)
    binding(out, at(-218), 113, 6, 6)
    binding(out, at(-181), 114, 6, 6)

    for offset, foot in [(-92, 156), (-50, 163), (-9, 152)]:
        prop(out, at(offset), 125, foot, 5)

    spikes = [(-101, 86), (-66, 84), (-31, 86), (1, 88)]
    for (x0, y0), (x1, y1) in zip(spikes, spikes[1:]):
        chain(out, (at(x0), y0), (at(x1), y1), 5)

    for x, y in spikes:
        spike(out, at(x), y)


def lip(out):
    """The walk line of the mouth wears the cave's own cream crust."""
    mat = np.asarray(Image.open(BACKDROPS / 'mat-pb-shrine.png').convert('RGBA'))
    for first, last, rise in FLOOR:
        for offset in range(first * 16 + (8 if first == 1 else 0), last * 16):
            for row in range(-6, 14):
                ink = mat[16 + row, (offset * 1 + rise * 3) % mat.shape[1]]
                spot = out[WALK - rise + row, offset - FROM]
                if ink[3] > 200 and (row < 0 or spot[3]):
                    spot[:] = ink


def worn_corners(out):
    """No step of the mouth ends on a ruled edge: it is chipped here and there."""
    chance = np.random.default_rng(31)
    for (_, last, rise), (_, _, lower) in zip(FLOOR, [*FLOOR[1:], (0, 0, 0)]):
        column = last * 16 - FROM - 1
        bite = 0
        for row in range(WALK - rise + 3, WALK - lower + 2):
            bite = int(np.clip(bite + chance.choice([-1, 0, 0, 1]), 0, 2))
            out[row, column - bite + 1:column + 1] = 0
            edge_spot = out[row, column - bite]
            edge_spot[:3] = mix(edge_spot[:3].astype(float), rgb('#24464a'), 0.5).astype(np.uint8)

        out[WALK - rise, column - 1:column + 1] = 0
        out[WALK - rise + 1, column] = 0
