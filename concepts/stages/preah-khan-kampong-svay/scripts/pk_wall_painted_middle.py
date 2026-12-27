"""The middle of the Outer Wall, from its high broken wall to the breach. It is done: nobody changes a number of it any more, and
its pictures stay the same files."""
import numpy as np

import pk_wall_painted_block as block
import pk_wall_painted_lamp as lamp
import pk_wall_painted_roof as roof
import pk_wall_painted_walls as walls
import pk_wall_painted_wood as wood
from pk_wall_painted_cut import FIRST
from pk_wall_painted_far import plains, shore
from pk_wall_painted_plan import LAMP
from pk_wall_painted_save import cropped, line_of, save
from pk_wall_painted_sky import sky
from pk_wall_painted_works import (
    FLICKERS, IN_FRONT, LOAD_FRAME, MASSES, MIDDLES, PICTURES, SWINGS, UNDER_THE_RING)

__all__ = ['IN_FRONT', 'IN_GALLERIES', 'MAKERS', 'MASSES', 'MIDDLES', 'PICTURES', 'others']

MAKERS, IN_GALLERIES = (walls, roof, wood, block), ()
LAMP_HALF = 11


def load():
    x0, y0, x1, y1 = LOAD_FRAME
    frame = (slice(y0, y1), slice(x0 - FIRST, x1 - FIRST))
    held = block.hanging()
    for name, aside in SWINGS.items():
        swung = held.copy()
        swung[UNDER_THE_RING:] = np.roll(held[UNDER_THE_RING:], aside, 1)
        save(name, swung[frame], 32)
    save('painted-hook', block.hook()[frame], 24)
    save('painted-stone', block.stone(), 24)


def lamps():
    left, _top = LAMP
    for name, aside in FLICKERS.items():
        piece, column, row = cropped(lamp.lamp(aside), left + LAMP_HALF)
        save(name, piece, 40)
    print(line_of('painted-lamp', piece, column, row))
    save('halo-oil', lamp.halo(), 12, 'fx')


def others():
    load()
    lamps()
    save('painted-sky', sky(), 80)
    save('painted-shore', shore(), 40)
    save('painted-plain', plains(), 40)
