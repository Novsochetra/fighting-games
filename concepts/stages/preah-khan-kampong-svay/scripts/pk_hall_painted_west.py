"""The hall between the landing and the bay, out of `gal-landing`, `gal-landing-2` and `gal-landing-parts`: its two pillars, its
floor over the water, the slab that fell from it, and the jamb he comes down past. The wall behind it is the landing's.

    ~/flux3-env/bin/python pk_hall_painted_west.py
"""
import numpy as np

from pk_hall_painted_keep import kept
from pk_hall_painted_scene import NOBODYS, OVER, put, taken, tall
from pk_hall_painted_west_fronts import FLOORS, HALL, WIDE, cut_out, fronts
from pk_hall_painted_west_jamb import jamb
from pk_hall_painted_west_light import crowned, wetted
from pk_hall_painted_west_pillars import pillar
from pk_hall_painted_west_stones import JOINT, painted
from pk_wall_painted_cut import mended

# what broke off the hall's floor, with its broken end and its foot: its flat top is walked on. Its box, from each row on its first
# and past its last column, how much of its light, and how many rows of it are over the water
SLAB, SLAB_AT = (313, 168, 361, 191), (227, 175)
SLAB_ENDS = ((168, 313, 356), (169, 313, 358), (171, 313, 359), (178, 313, 360), (180, 313, 361), (186, 313, 360))
SLAB_LIGHT, SLAB_WET = 0.9, ((190, 0.86), (194, 0.6))
# the wall beside it ends before it: a joint under the two rows that are walked on, and a chipped corner: offset, first row, past the last
BESIDE_IT = ((244, 177, 195), (245, 177, 180), (246, 177, 178))
# the first columns and rows of its two pillars; the one before the sky carries the broken band, so its flat head comes up to that
# by a row of its own
WEST_AT, EAST_AT, HEAD = (121, 86), (220, 71), 2


def slab():
    on, (column, row) = tall(), SLAB_AT
    put(on, taken('a', SLAB, rows=SLAB_ENDS), column, row, light=SLAB_LIGHT)
    for offset, first, past in BESIDE_IT:
        on[OVER + first:OVER + past, offset] = (JOINT, 0, NOBODYS)
    steps = [(first - row, left) for first, left in SLAB_WET]

    return painted(wetted(crowned(on[OVER + row:, column:]), steps), row)


def main():
    kept('jamb', jamb(), 32, camera=0, anchor='left', behind=False)
    east = mended('pillar-hall-east')
    for name, piece, (column, row) in (('west', pillar(), WEST_AT), ('east', np.insert(east, HEAD, east[HEAD], 0), EAST_AT)):
        kept(f'pillar-hall-{name}', piece, 32, camera=column, top=row)
    row = FLOORS[2][2] - 1
    kept('hall-front', cut_out(fronts(), HALL, WIDE, row), 56, camera=HALL, top=row, anchor='left', behind=False)
    kept('fallen-slab', slab(), 32, camera=SLAB_AT[0], top=SLAB_AT[1], anchor='left', behind=False)


if __name__ == '__main__':
    main()
