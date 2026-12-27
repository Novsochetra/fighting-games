"""The road past the last tower with the quay he casts off from (`moat/near-road`). The road is that of `pk_hall_painted_road.py`,
to the pixel; from offset -12 on lies the length of old quay of the sheet `moat-landing-parts-own`, stone by stone, in place of the pale one.
Its last ripples (`moat/near-quay-ripples`) lie before the lake.

    ~/flux3-env/bin/python pk_moat_painted_near_quay.py
"""
import numpy as np
from PIL import Image

from pk_hall_painted_drain import MOAT as PUT_AWAY
from pk_moat_painted_keep import kept
from pk_moat_painted_own import block, filled, ragged, ringed, slab
from pk_moat_painted_tones import water_at
from pk_wall_painted_cut import lay_on, solid

# the road's own columns, and the row of the picture that the quay's top is on; its rows down to the screen's foot
ROAD, TOP, WIDE, HIGH = 316, 25, 96, 32
# the slabs, seven rows and a joint under them: box on the sheet, kind, column of the quay, so many columns wider
SLABS = (((101, 12, 132, 19), 'sand', 1, 2), ((133, 12, 155, 19), 'umber', 35), ((156, 12, 171, 19), 'sand', 58, 3),
         ((172, 12, 190, 19), 'brown', 77, 1))
# the blocks: box, kind, column, row, so many columns wider. The wall ends in steps under the last slab, the lowest stone farthest in
BLOCKS = (((101, 20, 118, 30), 'umber', 1, 8, 2), ((119, 20, 145, 31), 'sand', 21, 8, 4), ((145, 20, 163, 31), 'rust', 52, 8, 2),
          ((165, 20, 181, 29), 'brown', 73, 8, 4), ((101, 31, 123, 43), 'brown', 1, 20), ((129, 33, 153, 43), 'umber', 24, 20),
          ((154, 33, 168, 43), 'rust', 49, 20, 2), ((169, 29, 193, 43), 'sand', 66, 18))
# how far the dark behind the stones goes: rows, and past which column. Past it is the near water, by its row on the screen
DARK = ((0, 8, WIDE), (8, 18, 94), (18, 25, 91), (25, HIGH, 89))
WALK = 184
# what is under the water, from this row of it on, is only guessed at through that: how far there the last stones go, and how far the
# older road's go on into them, each two rows alike
UNDER, LAST, OLD = 12, (92, 86, 89, 80, 84, 73, 82, 77, 70, 79), (0, 6, 2, 10, 4, 13, 7, 3, 11, 5)
# and how far its own water goes on in ripples into the sun's way over the lake, row by row from under the raft's last log on. The stroke of the
# approved screen on rows 211 and 212 stays whole
RIPPLES, OUT = 199, (2, 5, 5, 12, 12, 3, 9, 9, 6, 13, 4, 4, 1, 1, 7, 7, 11)


def quay():
    on = np.zeros((HIGH, WIDE, 4))
    for first, past, end in DARK:
        filled(on[:past], 0, end, first)
    for box, kind, column, row, *more in BLOCKS:
        ringed(on, block(box, kind, *more), column, row)
    for box, kind, column, *more in SLABS:
        lay_on(on, slab(box, kind, *more, higher=0), column, 0)

    for number, end in enumerate(LAST):
        on[UNDER + number * 2:, end:][:2] = 0

    return beside_the_water(on)


def beside_the_water(on):
    water = np.dstack([np.broadcast_to(water_at(WALK + np.arange(HIGH))[:, None], (HIGH, WIDE, 3)), np.full((HIGH, WIDE), 255.0)])

    return np.where(solid(on)[..., None], on, water)


def carried_on(on):
    """Under the water no upright joint parts the older stones from the quay's: here more of them, there less, goes on, turned over."""
    for number, far in enumerate(OLD):
        rows = slice(TOP + UNDER + number * 2, TOP + UNDER + number * 2 + 2)
        on[rows, ROAD:ROAD + far] = on[rows, ROAD - far:ROAD][:, ::-1]

    return on


def road():
    on = np.array(Image.open(PUT_AWAY / 'near-quay.png').convert('RGBA')).astype(float)
    on[:, ROAD:] = 0

    return on


if __name__ == '__main__':
    done = kept('near-road', carried_on(lay_on(road(), quay(), ROAD, TOP)))
    assert (done[:, :ROAD] == road()[:, :ROAD]).all()
    kept('near-quay-ripples', ragged(RIPPLES, OUT))
