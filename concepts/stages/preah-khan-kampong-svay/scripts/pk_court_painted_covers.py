"""What the hero hides behind in the Garuda Court: the piece of the cornice that fell and leans on a stump of the wall
(`court/cornice-fallen`), out of the sheet `court-parts`, and the broad stump (`court/stump-broad`), out of `court-scene`. The small
stones are theirs alone, so they stand out before the wide slabs of the plinth.

    ~/flux3-env/bin/python pk_court_painted_covers.py
"""
import numpy as np

from pk_court_painted_cut import of_the_scene, off_the_sheet, screen
from pk_court_painted_gilt import gilded
from pk_court_painted_save import kept
from pk_court_painted_soft import boxed, worn
from pk_court_painted_torn import air
from pk_wall_painted_cut import flip, lay_on

# its box on the sheet, and the screen's column and row of it
FALLEN, FALLEN_AT = (8, 108, 80, 154), (62, 137)
# the middle of the place he is safe in behind the fallen piece, from its foot to the stump's end
SHELTER = 100
STONES = ((8, 108, 80, 154, 'carved-umber'), (53, 117, 67, 131, 'umber'), (66, 117, 80, 130, 'pale'),
          (66, 130, 80, 143, 'rust'), (53, 128, 66, 143, 'umber'), (53, 143, 64, 154, 'brown'), (64, 143, 80, 154, 'wine'))
# the broad stump in the scene, the screen's column and row of it, and its stones
STUMP, STUMP_AT = (221, 143, 262, 184), (219, 142)
SLAB, SLAB_ENDS = (221, 143, 262, 151, 'carved-sand'), 261
BROAD = (SLAB, (221, 151, 240, 173, 'wine'), (240, 151, 262, 171, 'pale'), (221, 173, 234, 184, 'umber'),
         (233, 170, 249, 184, 'rust'), (249, 170, 262, 184, 'brown'))
# their slabs are honey, and lighter than the plinth, but no floor: no row of light on them, and their corners are gone
LIGHTER, STONE_LIGHT, DULL = 1.2, 0.4, 2
CHIPS = ((219, 142, 222, 144), (232, 142, 235, 143), (251, 142, 256, 143), (258, 142, 260, 145))
CORNERS = ((106, 137, 108, 138), (117, 137, 120, 138), (131, 137, 134, 139))
# the stump under the fallen piece needs a longer upper stone, as Krut lands on it: that of the broad one, turned over, by its
# columns in the scene, its rows, and the column of the fallen piece's box it begins at
LONGER, LONGER_AT = (221, 143, 250, 152), 43
# the fallen piece itself: columns and rows of the box it is alone in
LEANS = ((0, 0, 49, 46), (0, 4, 53, 9), (0, 9, 54, 46), (0, 13, 57, 27))


def leaning(shape):
    out = np.zeros(shape, bool)
    for left, top, past, foot in LEANS:
        out[top:foot, left:past] = True
    # its lower edge is a slope; what is under it is the stump's
    rows, columns = np.mgrid[:shape[0], :shape[1]]

    return out & (rows * 2 < 98 - columns * 1.08)


def fallen():
    piece, on = off_the_sheet(FALLEN), screen()
    alone = np.where(leaning(piece.shape[:2])[..., None], piece, 0)
    slab = flip(boxed(of_the_scene(LONGER), (SLAB,), LONGER[:2], LIGHTER, dull=DULL))
    left, top = FALLEN_AT
    lay_on(on, boxed(piece, STONES, FALLEN[:2], STONE_LIGHT), left, top)
    lay_on(on, slab, left + LONGER_AT, top)
    on = worn(on, CORNERS)

    return lay_on(on, boxed(alone, ((*FALLEN, 'carved-sand'),), FALLEN[:2], LIGHTER), left, top)


def beside():
    """The painting's sky beside the broad stump: over its slab the sun on it is as light, so there it is only what is past its end."""
    _, top, past, foot = SLAB[:4]
    sky = air()
    sky[top:foot, :past] = np.arange(past) >= SLAB_ENDS

    return sky


def stump():
    left, top, past, foot = STUMP
    piece, sky = of_the_scene(STUMP), beside()
    piece[sky[top:foot, left:past]] = 0
    done = boxed(piece, BROAD, STUMP[:2], STONE_LIGHT)
    done[:9] = boxed(piece, (SLAB,), STUMP[:2], LIGHTER, dull=DULL)[:9]
    on = worn(lay_on(screen(), done, *STUMP_AT), CHIPS)

    return gilded(on, sky, (STUMP_AT[0] - left, STUMP_AT[1] - top))


if __name__ == '__main__':
    kept('cornice-fallen', fallen(), 60, middle=SHELTER)
    kept('stump-broad', stump(), 48)
