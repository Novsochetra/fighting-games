"""The paving before the raft that comes up behind it, and the well's drum going down behind its arches while
the water that ran over it falls: the very drum the raft came up in (`rework/d-head`, cut by np_rides_drum.py).
Run it after np_zone_island_stone.py.

`ride/np-well-curb.png` is the paving's whole face, its arches open: the raft lies and goes
down behind it. `ride/np-well-face.png` is as much of it as stands over the lake's line, and
`ride/np-well-sinks-*.png` the same with the drum in its arches, on its way down.
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, save
from np_rides_drum import FOOT, LAKE_LINE, LEFT, RIGHT, WIDE, drum
from np_spray import tinted
from np_water_falls import ISLAND, inked
from np_water_join import placed, turned
from np_water_pieces import low_foam

# the column the drum ends before: past its own right side, inside the second arch
DRUM_RIGHT = 168
# so much more of the paving at both sides hides the raft as it is dragged off to the right behind it
DRAGGED = 36

# how far down the drum is in each picture of its going
SUNK = (0, 9, 23, 41, 62)
# the clear water laid over what stands in it: down to which row, how much of the stone is left, and
# the water's own colour there, as clear-water/ draws it on the road
WATER = ((41, 0.91, (77, 214, 208)), (59, 0.76, (29, 160, 180)), (70, 0.47, (4, 86, 118)), (FOOT, 0.4, (4, 84, 114)))
# where the painted foam of the air it lets go lies over its rim: column, row, turned round
FOAM = ((2, -7, False), (62, -5, True), (110, -8, False))


def soaked(stone):
    values = np.asarray(stone).astype(float)
    top = 0
    for foot, left, water in WATER:
        rows = slice(max(top, LAKE_LINE), foot)
        values[rows, :, :3] = values[rows, :, :3] * left + np.array(water) * (1 - left)
        top = foot

    return Image.fromarray(values.round().astype(np.uint8), 'RGBA')


def paving(right, left=LEFT):
    return Image.open(BACKDROPS / 'dress/is-joins.png').convert('RGBA').crop((left, 0, right, FOOT))


def bubbling(stone, sunk):
    """The air the drum lets go over its rim on its way down, dim as it is under the lake."""
    for left, over, is_turned in FOAM:
        foam = inked(low_foam()[1], ISLAND)
        foam = tinted(turned(foam) if is_turned else foam, (0.62, 0.84, 0.86))
        stone.alpha_composite(placed(foam, stone.size, (left + sunk // 3, sunk + over)))


def going(face, sunk):
    """The drum in the arches with its rim `sunk` rows down."""
    behind = Image.new('RGBA', face.size, (0, 0, 0, 0))
    behind.paste(drum().crop((LEFT, 0, DRUM_RIGHT, FOOT)), (0, sunk))
    behind = soaked(behind)
    if sunk > LAKE_LINE:
        bubbling(behind, sunk)

    behind = np.array(behind)
    behind[np.array(face)[..., 3] > 0] = 0
    whole = Image.fromarray(behind)
    whole.alpha_composite(face.crop((0, 0, face.width, LAKE_LINE)))

    return whole


def build():
    face = paving(RIGHT)
    save(paving(RIGHT + DRAGGED, LEFT - DRAGGED), 'ride/np-well-curb.png')
    save(face.crop((0, 0, WIDE, LAKE_LINE)), 'ride/np-well-face.png')
    for look, sunk in enumerate(SUNK):
        save(going(paving(DRUM_RIGHT), sunk), f'ride/np-well-sinks-{look}.png')


if __name__ == '__main__':
    build()
