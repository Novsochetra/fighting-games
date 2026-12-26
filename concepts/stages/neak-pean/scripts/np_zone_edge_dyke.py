"""The dyke of Baray's Edge: its whole face as four pictures laid over the road (`dress/ed-dyke-a..d`), and the
tile kit under them (`np-dyke`), cut from the same wall."""
from functools import lru_cache, partial

import numpy as np
from PIL import Image

import np_zone_edge_age as age
import np_zone_edge_bank as bank
import np_zone_edge_firm as firm
import np_zone_edge_foot as foot
import np_zone_edge_steps as steps
import np_zone_edge_stone as stones
import np_zone_edge_turf as turf
import np_zone_edge_walk as walk
from np_art import graded
from np_kit_sheet import CELL, atlas, mat
from np_zone_edge_wall import TALL, WIDE, at_world, lay, surface, wall

# the rows of the screen the pictures show
ROWS = (96, 216)
# where one picture gives way to the next, as offsets
CUTS = {'a': (-300, 108), 'b': (108, 452), 'c': (452, 836), 'd': (836, 1044)}

# every step's stone: (offset of its outer edge, row of its top, the stone's spot in the wall's painting, side)
STEPS = [
    (20, 176, (22, 425), 'l'), (36, 168, (39, 310), 'l'), (52, 160, (50, 80), 'l'), (68, 152, (20, 453), 'l'),
    (84, 144, (38, 458), 'l'), (100, 136, (129, 360), 'l'), (292, 128, (17, 160), 'l'),
    (452, 168, (131, 106), 'l'), (468, 152, (33, 188), 'l'), (484, 136, (39, 310), 'l'),
    (836, 160, (22, 425), 'l'), (852, 152, (50, 80), 'l'),
    (980, 152, (131, 106), 'r'), (996, 160, (20, 453), 'r'), (1012, 168, (38, 458), 'r'), (1028, 176, (39, 310), 'r'),
]


def stepped(canvas):
    """A step's own block stands before the wall behind it, the lowest before the ones over it."""
    for offset, row, spot, side in sorted(STEPS, key=lambda step: step[1]):
        block = stones.stone(*spot)
        left = offset - 1 if side == 'l' else offset + 1 - block.width
        lay(canvas, block, left, row - 1)


# the dyke's end under the jetty, down in the lake: (offset of a stone's outer edge, row of its top, its spot)
END = [(1036, 206, (39, 310)), (1041, 196, (22, 425)), (1034, 187, (38, 458))]
WET = dict(multiply=(0.72, 0.74, 0.66), saturation=0.85)


def ended(canvas):
    """Whole stones that stick out past each other, or the wall ends in the water on one upright line."""
    for offset, row, spot in END:
        block = graded(stones.stone(*spot), **WET)
        lay(canvas, block, offset - block.width, row)


# the vaults' far mouths, (first offset, last), and the row under the lake's line where the pale water in them ends;
# the wall's own wet foot goes on from there, so the lake before the road lies over it
# between them
MOUTHS, PIER, DROWNED = [(872, 916), (944, 966)], (916, 940), 197


def drowned(canvas):
    for start, end in MOUTHS:
        part = canvas[DROWNED:216, at_world(start):at_world(end)]
        foot = canvas[DROWNED:216, at_world(PIER[0]) + np.arange(end - start) % (PIER[1] - PIER[0])]
        clear = part[..., 3] == 0
        part[clear] = foot[clear]


# the sluice's broken channel, from the dyke's end to the treads out of it
CHANNEL = (372, 444)


def grown(canvas):
    """The turf along the top, its locks over the corners."""
    turf.run(canvas, -300, 20, 184, turf.DRY, shift=60)
    turf.run(canvas, 100, 292, 136, turf.DRY, shift=70, left=0)
    turf.run(canvas, 292, 374, 128, turf.DRY, shift=300, left=1)
    turf.lock(canvas, 'l', 3, 836, 160)
    turf.run(canvas, 852, 980, 152, turf.GREEN, shift=180, left=2, right=0)


def face():
    """The whole dyke, clear where the lake or the sky is seen."""
    out = wall()
    rows = np.arange(TALL)[:, None]
    out[np.broadcast_to(rows < surface()[None], out.shape[:2])] = 0

    culvert, vault, narrow = stones.arches()
    lay(out, culvert, 114, 136, pierces=True)
    lay(out, narrow, 915, 141, pierces=True)
    lay(out, vault, 842, 141, pierces=True)
    out[np.broadcast_to(rows < surface()[None], out.shape[:2])] = 0
    ended(out)

    stepped(out)
    bank.bank(out)
    out = weathered(out)
    drowned(out)

    steps.laid(out)
    foot.laid(out, bank.roots())
    grown(out)
    # it ends behind the sluice's first pillar, or a box of turf stands in the gate
    out[:168, at_world(356):at_world(374)] = 0

    return out


def weathered(canvas):
    rows = np.arange(TALL)[:, None] * np.ones(WIDE, int)
    out = age.aged(canvas, stones.joined, np.maximum(rows - surface()[None], 0), rows)
    # the sill and the bed the lake falls over are never dry
    channel = slice(at_world(CHANNEL[0]), at_world(CHANNEL[1]))
    out[:, channel] = age.aged(canvas, stones.joined, rows + TALL, rows + TALL)[:, channel]

    return firm.firmed(canvas, out, age.TIDE - 8)


@lru_cache(maxsize=None)
def whole():
    return face()


def part(name):
    """One of the four pictures that lie side by side over the road."""
    start, end = CUTS[name]

    return Image.fromarray(whole()[ROWS[0]:ROWS[1], at_world(start):at_world(end)])


@lru_cache(maxsize=None)
def kit():
    """The tile kit under the pictures: solid wall, its open sides bare, as the pictures' own stones stand there."""
    fill = age.aged(wall(), stones.joined, np.full((TALL, WIDE), TALL), np.full((TALL, WIDE), 0))
    bare = {hand: np.zeros((CELL * 8, CELL, 4), np.uint8) for hand in 'lr'}
    corner = {f'{end}{hand}': np.zeros((CELL, CELL, 4), np.uint8) for end in 'tb' for hand in 'lr'}
    run = np.concatenate([np.zeros((CELL, WIDE, 4), np.uint8), fill[136:136 + CELL]])
    run = walk.topped(run, wall())
    tops = {'run': run, **{name: run[:, 480:480 + CELL] for name in ('l', 'r', 'one')}}

    return dict(tops=tops, sides=bare, corners=corner, feet=np.zeros((CELL, WIDE, 4), np.uint8), fill=fill,
                shade=(30, 52, 52), round=((0,), (0,)))


PICTURES = {
    **{f'dress/ed-dyke-{name}': partial(part, name) for name in CUTS},
    'kit-np-dyke': lambda: Image.fromarray(atlas(kit())),
    'top-np-dyke': lambda: Image.fromarray(mat(kit())),
    'fill-np-dyke': lambda: Image.fromarray(walk.walked(wall())[1]),
}
