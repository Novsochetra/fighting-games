"""The carved cornice of the Garuda Court over the way in: the carved band of the scene's own cornice, and over it slabs of the plinth of
`court-parts`, which the fight's screen does not have; both end in a broken stone. `pk_court_painted_way` lays it on."""

from pk_court_painted_cornice import ROWS, UPPER
from pk_court_painted_cornice import cornice as over_the_fight
from pk_court_painted_cut import in_kind, off_the_sheet, screen
from pk_wall_painted_cut import flip, lay_on, solid

# the plinth's slabs on the sheet with their joints: columns, and the row of their upper edge; and where each lies, by its last offset
SLAB_ROWS = (168, 177)
SLABS = (((66, 106), 'umber', 0), ((145, 175), 'sand', -40), ((8, 66), 'brown', -70))
# where each part of it is broken off: rows of the screen, and the offset it begins at; and the chips of its last slab
ENDS = ((42, 44, -96), (44, 49, -98), (49, 51, -97), (51, 54, -94), (54, 60, -92), (60, 63, -88))
# the carved band by the offsets of the fight's own, turned over
BAND = (60, 160)


def cornice(first):
    top, foot = ROWS
    on, fight = screen(), over_the_fight()
    left, past = BAND
    band = flip(fight[top + UPPER:foot, left:past])
    lay_on(on, band, first - (past - left), top + UPPER)
    for (x0, x1), kind, last in SLABS:
        slab = off_the_sheet((x0, SLAB_ROWS[0], x1, SLAB_ROWS[1]))
        slab = in_kind(slab, solid(slab), kind, most=10)
        lay_on(on, slab, first + last - (x1 - x0), top)
    for row, past_row, begins in ENDS:
        on[row:past_row, :first + begins] = 0

    return on
