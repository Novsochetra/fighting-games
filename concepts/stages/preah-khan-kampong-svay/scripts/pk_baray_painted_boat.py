"""The old boat that the lake left lying on its bed (`baray/old-boat`), whole out of the sheet `baray-parts`: it lies in the mud, with
its shadow on the plates before it and the last of them over its keel.

    ~/flux3-env/bin/python pk_baray_painted_boat.py
"""
import numpy as np

from pk_baray_painted_mud import SCREEN, laid
from pk_baray_painted_mud_ends import mud
from pk_baray_painted_parts import part
from pk_baray_painted_plates import moved
from pk_baray_painted_tones import graded, in_few, kept
from pk_wall_painted_cut import lay_on, solid

# the columns of the isle's layer the picture has: past the last of them the approved screen by the water begins
FIRST, PAST = 280, 446
# the boat's own first column and row; old wood, greyer than painted
AT, COLOURS, OWN = (284, 108), 26, 0.25
WOOD = (('#cca176', '#cbae7e'), ('#b08661', '#a98a62'), ('#906648', '#876a4c'), ('#825b41', '#785d43'), ('#694937', '#604a37'),
        ('#52392c', '#4b3a2d'), ('#3e2c23', '#3a2d24'))
# its shadow falls so many rows down and columns to the right of it, and leaves so much of the mud's light
FALLS, SHADE = ((0, 2), (1, 4), (3, 6), (5, 7)), (0.8, 0.74, 0.71)
# the plates its stern and its keel have sunk behind: turned over or not, column and row
PLATES = (('husk', True, 282, 159), ('fan', False, 296, 161), ('table', True, 317, 160), ('trowel', False, 396, 157))


def boat():
    return in_few(graded(part('boat'), WOOD, OWN), COLOURS, rounds=0)


def lying():
    """The boat, what lies before its keel, and the shadow on all of that."""
    ground, on = mud(FIRST, PAST), np.zeros((SCREEN, PAST - FIRST, 4))
    lay_on(on, boat(), AT[0] - FIRST, AT[1])
    own = solid(on)
    shadow = np.any([moved(own, *step) for step in FALLS], 0) & solid(ground) | own
    on[shadow & ~own] = ground[shadow & ~own]
    for name, turned, column, row in PLATES:
        before = laid(on.copy(), name, turned, column - FIRST, row)
        own &= (before == on).all(-1)
        on = before
    on[shadow & ~own, :3] *= SHADE

    return on


if __name__ == '__main__':
    kept('old-boat', lying())
