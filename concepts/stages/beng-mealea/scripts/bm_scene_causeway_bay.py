"""What hangs over the camp's open bay: the raiders' loading deck laid where the vault's crown was
(`decks/moat-crown`), and a lamp on its beam (`dress/moat-lamp-bay-0..3`)."""
import numpy as np

from bm_props_bits import beam
from bm_props_decks import plank_ends
from bm_props_lamps import hanging_lamp, lit
from bm_props_matter import blank, cropped, painted, put
from bm_props_parts import girt, knot, shaded
from bm_props_shapes import stone as block
from bm_props_sun import in_the_light_of
from bm_props_wood import board

# the deck's planks, and how far under them lie the stones it is propped on, on its left and on its right
WIDE, WALK, LEFT_FOOT, RIGHT_FOOT = 64, 1, 15, 17
ROPE, LAMP_FOOT = 7, 13


def crown_deck():
    """Boards across two long baulks, one behind the other, on a block of wood at each end; nothing stands under it."""
    out = blank(WIDE + 6, 26)
    put(out, board(WIDE - 12, 6, 12, base=0.34), 'old_timber', 11, 10)
    put(out, board(WIDE + 2, 8, 31, base=0.6), 'old_timber', 1, 7)
    shaded(out, (4, 8, WIDE + 1, 10), 0.26)
    for x, foot, seed in ((4, LEFT_FOOT, 5), (WIDE - 9, RIGHT_FOOT, 6)):
        put(out, block(11, foot - 13 + 2, seed, base=0.5, wear=0), 'old_timber', x, 14)

    planks = plank_ends(blank(WIDE, 9), WIDE, 11, wides=(6, 12), low=4)
    seen = ~np.isnan(planks.light)
    put(out, np.where(seen, planks.light * 0.9, np.nan), 'new_timber', 3, 0)
    for x in (12, 50):
        for thick in range(3):
            girt(out, 7 + thick * 3, x + thick, x + 5 + thick, thick=2)

        knot(out, x + 1, 9)

    # a raking strut from the west stones to the beam
    beam(out, (6, 24), (17, 15), 4, 'old_timber', 9, base=0.5)

    return painted(in_the_light_of(out, 'moat'), 'moat')


def bay_lamp(frame):
    """A clay lamp on three cords; its last row is the bowl's."""
    lamp = hanging_lamp(ROPE)

    return painted(lit(cropped(lamp, (0, 0, 15, ROPE + 18)), [(7, ROPE + LAMP_FOOT - 2)], reach=8)[frame], 'moat')
