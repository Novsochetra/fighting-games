"""The ground of the way in to the Garuda Court (`court/terrace`): the terrace with its stepped arch, the step down and the left base as far
as the fight's screen. The arch is that of `court-more-2`, stone by stone, set as narrow as the game's own passage; the slabs are those
of its terrace and of the plinth of `court-parts`, and under them lie whole stones of the plain wall `wall-face-2`, as in the fight.

    ~/flux3-env/bin/python pk_court_painted_terrace.py
"""
import numpy as np

from pk_court_painted_cut import off_the_sheet, screen
from pk_court_painted_floor import EDGE, MEET, SHARES, SLAB_LIGHT, stone
from pk_court_painted_save import kept
from pk_court_painted_soft import RAMPS, boxed
from pk_court_painted_way import END, FIRST, own
from pk_hall_painted_roof_stones import JOINT, KINDS
from pk_wall_painted_cut import LUMA, flip, keyed, lay_on, solid
from pk_wall_painted_edges import toned_as
from pk_wall_painted_fitted import fitted

# what one walks on: the slabs of the plinth on its sheet by their columns, turned over or not, and how many columns wider; the
# offset each begins at, the row of its light upper edge (one over the row the game walks on), and the kind
LEDGE = (168, 176)
SLABS = (
    ((106, 145), False, 0, -151, 151, 'sand'), ((66, 106), True, 0, -112, 151, 'honey'),
    ((174, 205), True, -15, -72, 159, 'sand'),
    ((145, 174), False, 0, -56, 167, 'honey'), ((8, 66), True, -30, -27, 167, 'sand'),
)
# the stones of the arch in the painting, their kind, and the offset and the row each lies at
ARCH = (
    ((57, 170, 85, 181), 'honey', -139, 160), ((85, 170, 105, 181), 'sand', -112, 160), ((105, 170, 132, 181), 'honey', -93, 160),
    ((51, 181, 76, 191), 'sand', -145, 169), ((43, 190, 67, 201), 'honey', -152, 178), ((37, 200, 59, 211), 'sand', -157, 188),
    ((37, 210, 55, 229), 'honey', -156, 198),
    ((114, 181, 138, 191), 'honey', -88, 169), ((123, 190, 144, 201), 'sand', -80, 178), ((131, 200, 151, 211), 'honey', -72, 188),
    ((133, 210, 150, 229), 'sand', -70, 198),
)
# the stones under it all: number in the plain wall, kind, offset, row, wider, higher
STONES = (
    ('12', 'umber', -153, 161), ('20', 'brown', -67, 168),
    ('54', 'rust', -57, 177, -5), ('45', 'brown', -18, 177),
    # the last of each course but the first goes on in the fight's own floor
    ('-33', 'umber', -51, 195), ('37', 'brown', -5, 194), ('-66', 'brown', -51, 209), ('44', 'rust', -10, 208),
)
# where it is stone all the way down, joints and all: offsets, and the first row
STONE = ((-150, -72, 154), (-72, -56, 162), (-56, 0, 170))

# a dark row over what is walked on, as in the fight: it hides the edge of the game's own ground sheet
FLOORS = ((-151, -72, 150), (-72, -56, 158), (-56, 0, 166))


def slab(columns, turned, wider, kind):
    left, past = columns
    piece = off_the_sheet((left, LEDGE[0], past, LEDGE[1]))
    piece = boxed(piece, ((left, *LEDGE[:1], past, LEDGE[1], kind),), (left, LEDGE[0]), 0, SLAB_LIGHT)
    piece = in_the_evening(piece)
    piece = fitted(piece, wider) if wider else piece

    return flip(piece) if turned else piece


def in_the_evening(piece):
    """The light on the two rows of a slab's upper edge, as on those of the fight; two darker pixels where it ends."""
    for row, tones in enumerate(EDGE):
        light = piece[row, :, :3] @ LUMA
        tone = np.array(tones)[(light[:, None] < np.array(SHARES) * np.median(light)).sum(1)]
        tone[-2:] = MEET[row]
        piece[row, :, :3] = KINDS['sand'][tone]

    return piece


def arch(on):
    art = own(END)
    for box, kind, offset, row in ARCH:
        piece = keyed(art, box)
        cool = piece[..., 2] > piece[..., 0]
        piece[cool] = 0
        lay_on(on, boxed(piece, ((*box, kind),), box[:2], 0, 6), FIRST + offset, row)

    return on


def picture():
    on = screen()
    for left, past, top in STONE:
        on[top:, FIRST + left:FIRST + past] = (*JOINT[0], 255)
    for number, kind, offset, row, *longer in STONES:
        lay_on(on, stone(number, kind, *longer), FIRST + offset, row)
    for row in range(169, 216):
        half = 16 if row < 178 else 24 if row < 188 else 32
        on[row, FIRST - 104 - half - 6:FIRST - 104 + half + 6] = 0
    arch(on)
    for columns, turned, wider, offset, row, kind in SLABS:
        lay_on(on, slab(columns, turned, wider, kind), FIRST + offset, row)
    on[:, FIRST:] = 0
    for left, past, row in FLOORS:
        on[row, FIRST + left:FIRST + past] = on[row + 3, FIRST + left:FIRST + past]
        edge = on[row:row + 1, FIRST + left:FIRST + past]
        edge[:] = toned_as(edge, solid(edge), lambda _step: 2, RAMPS)

    return on


if __name__ == '__main__':
    kept('terrace', picture(), 72, anchor='left', first=FIRST)
