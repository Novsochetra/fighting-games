"""How the plates of a bank are laid beside each other (`pk_baray_painted_bank.py`, `pk_baray_painted_bank_ends.py`), the sheet
`baray-things`' clay in the cracks between them.
"""
import numpy as np

from pk_baray_painted_plates import LIT, STRIP, moved, mud
from pk_baray_painted_stones import STONES, thing
from pk_sheet import onto
from pk_wall_painted_cut import LUMA, flip, lay_on, solid, there_and_back
from pk_wall_painted_stones import parts

# the rows of the screen a picture of the bank has; its first four are clear
TOP, HIGH = 160, 56
# these lie over others of their own colour: a crack is left round them; and what is lighter than a joint and no larger than this is
# no plate, only what is left of one between two others
APART, CRUMB = ('whale', 'oval', 'fin'), 6
# the clay of the sheet in the cracks, in its rows there, laid from this offset on: how far below a plate it is seen at the water,
# and how wide a crack between two may be there
CLAY, FROM, UNDER, CRACK = (8, 188, 376, 205), 504, 3, 7
# its last rows are nearly black: only between these offsets, by the last water, are the cracks so deep; elsewhere it has its first ones
DEEP, BROWN = (594, 1112), 9
# how many columns of it the water has eaten away at its ends, row by row and over again, or a crack would end in an upright line
EATEN = (1, 0, 2, 3, 5, 4, 6, 3, 2, 4, 1)


def clay(over, first, black=DEEP):
    """The sheet's clay in every crack between the plates of a mask, and a little of it under the last ones. `first`: the mask's
    first offset; the clay is the same wherever two lengths of the bank meet; `black`: between which offsets it is so deep."""
    left, top, right, foot = CLAY
    art = mud((left, STRIP[1], right, STRIP[3]))[top - STRIP[1]:foot - STRIP[1]]
    offsets, round_trip = np.arange(over.shape[1]) + first, 2 * art.shape[1] - 2
    columns = there_and_back(art.shape[1], round_trip)[(offsets - FROM) % round_trip]
    deep, brown = (there_and_back(many, HIGH)[::-1, None] for many in (len(art), BROWN))
    rows = np.where((offsets >= black[0]) & (offsets < black[1]), deep, brown)
    below, above = (np.any([moved(over, 0, way * down) for down in range(1, CRACK)], 0) for way in (1, -1))
    edge = np.any([moved(over, 0, down) for down in range(1, UNDER)], 0)
    covered = over | edge | below & above
    eaten = np.array(there_and_back(len(EATEN), HIGH))
    for row in range(HIGH):
        columns_there = [moved(covered[row:row + 1], way * EATEN[eaten[row]], 0) for way in (1, -1)]
        covered[row] = covered[row] & columns_there[0][0] & columns_there[1][0]

    # what the plates close in on all sides is no water
    open_ground = parts(~(covered | over))

    return art[rows, columns] * (covered | over | ~np.isin(open_ground, open_ground[0]))[..., None]


def without_crumbs(plates, stones):
    found = parts(solid(plates) & ~stones & (plates[..., :3] @ LUMA >= LIT))
    names, counts = np.unique(found[found > 0], return_counts=True)

    return plates * ~np.isin(found, names[counts <= CRUMB])[..., None]


def around(mask):
    """The crack that is left round a plate."""
    return np.any([moved(mask, *step) for step in ((0, -1), (0, -2), (1, 0), (-1, 0))], 0)


def spread(placed, first, past):
    """Plates on nothing, and which of their pixels are of old stones."""
    plates = np.zeros((HIGH, past - first, 4))
    stones = np.zeros(plates.shape[:2], bool)
    for name, offset, row, turned in placed:
        piece = flip(thing(name)) if turned else thing(name)
        own = solid(lay_on(np.zeros_like(plates), piece, offset - first, row - TOP))
        if name in APART:
            plates[around(own)] = 0
        lay_on(plates, piece, offset - first, row - TOP)
        stones = stones & ~own | own & (name in STONES)

    return without_crumbs(plates, stones), stones


def laid(placed, first, past, colours=None, under=(), black=DEEP):
    """Plates and the clay between them, from one offset to another: the water beside them is left clear. `under`: more plates, that
    are seen only where the others leave a hole. Its stones keep their own colours."""
    plates, stones = spread(placed, first, past)
    if under:
        deep = spread(under, first, past)[0]
        deep[around(solid(plates))] = 0
        plates = lay_on(without_crumbs(deep, stones), plates, 0, 0)

    art = lay_on(clay(solid(plates), first, black), plates, 0, 0)
    if colours is None:
        return art

    return np.where(stones[..., None], art, onto(art, colours))
