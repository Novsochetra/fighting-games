"""The mouths of the old drain under the Conduit's floors, from chatgpt/rework/d-arches: each has its own
broken ring of blocks, set into the floor's wall, and what lies behind it.
"""
from np_zone_conduit_cells import cells
from np_zone_conduit_floor import laid

CELL = 4
# (the mouth's columns in the painting, its offset, its crown's row): the lamp under the landing, where
# the painted water lies at the drain's own line; the root under the first vault, two under the root hall
MOUTHS = [((9, 99), 8, 142), ((109, 216), 150, 158), ((226, 299), 584, 160), ((309, 373), 708, 160)]
ROWS = (103, 169)


def drains(canvas):
    painting = cells('d-arches', CELL, 72)
    for (left, right), offset, crown in MOUTHS:
        mouth = painting[ROWS[0]:ROWS[1], left:right]
        first = int((mouth[..., 3] > 0).any(1).argmax())
        laid(canvas, mouth[first:], offset, crown)
