"""The plinth under the great wall of the Garuda Court (`court/plinth-painted`) and the pedestal before the hole
(`court/pedestal-painted`), out of `court-scene`: its few wide slabs of honey stone, where they lie, with the shade that is painted on
them beside the pedestal and the fallen cornice.

    ~/flux3-env/bin/python pk_court_painted_plinth.py
"""
import numpy as np

from pk_court_painted_cut import of_the_scene, screen
from pk_court_painted_floor import stone
from pk_court_painted_save import kept
from pk_court_painted_soft import boxed, shaded, worn
from pk_hall_painted_roof_stones import JOINT
from pk_wall_painted_cut import LUMA, flip, lay_on

# the scene's plinth, and how far it is moved to the game's rows and to the fallen cornice of the sheet, which lies on the scene's
PLINTH, MOVED = (4, 149, 224, 184), (-4, -2)
# its stones from joint to joint in the scene: the ledge, and the wide slabs under it. Nothing red: a raider in a red vest fights
# before them
LEDGE = ((4, 149, 39, 157, 'honey'), (39, 149, 67, 157, 'sand'), (67, 149, 87, 157, 'honey'), (87, 149, 124, 157, 'sand'),
         (124, 149, 157, 157, 'honey'), (157, 149, 208, 157, 'sand'), (208, 149, 224, 157, 'honey'))
SLABS = ((4, 157, 28, 184, 'honey'), (28, 157, 60, 184, 'sand'), (60, 157, 112, 184, 'honey'), (112, 157, 172, 184, 'sand'),
         (172, 157, 224, 184, 'honey'))
# so many half tones lighter than the wall over it, as raiders in brown fight before it
SLAB_LIGHT = 0.7
# the back of the floor, seen before its foot
BACK = (4, 182, 224, 184, 'umber')
# beside the pedestal the scene's two slabs lie in a soft shade all round: whole stones of the plain wall lie there instead, most of
# each behind the pedestal. The screen's columns and rows of the place, and as in the floor each stone's number, kind, column and row
PLACE, OTHERS = (133, 155, 219, 180), (('9', 'umber', 134, 156, 0, -3), ('4', 'rust', 173, 156))
# redder and half a tone darker than the pedestal's own stone, so that it stands forward, and the hard shade of the pedestal on them: so many steps less, pixel by pixel
BEHIND, SHADE = 0.1, (4, 4)
# their joints are as brown as those of the stones round them. Each is worn off at its foot: from this row to that it goes on in its
# own lowest tone, all but one rounded corner
BROWN, WORN, ROUND = (66, 42, 29), (174, 179), ((133, 177, 135, 179), (133, 176, 134, 177))
# the shade beside the leaning cornice goes on
AGAIN = (102, 109, 95)
# the ledge is no floor: its corners at the joints are gone
CORNERS = ((0, 147, 4, 148), (34, 147, 37, 149), (55, 147, 58, 148), (62, 147, 66, 149), (81, 147, 83, 148), (143, 147, 147, 148),
           (152, 147, 154, 149), (207, 147, 211, 148))
# the pedestal by the boxes it fills in the scene, and its parts from joint to joint: it stands in the light that falls through the hole
OUTLINE = ((169, 150, 206, 158), (171, 158, 204, 161), (172, 161, 203, 170), (170, 170, 205, 176), (167, 176, 208, 184))
PARTS = ((167, 150, 208, 158, 'carved-sand'), (167, 158, 208, 161, 'carved-umber'), (167, 161, 208, 170, 'carved-pale'),
         (167, 170, 208, 176, 'carved-sand'), (167, 176, 208, 184, 'carved-sand'))
LIGHTER = 1.2
# so many rows of an upper edge have no light on them, as it is no floor
DULL = 2
CHIPS = ((165, 148, 168, 149), (199, 148, 202, 150), (180, 148, 182, 149), (163, 174, 165, 175), (201, 174, 204, 176))


def laid(piece, first):
    return lay_on(screen(), piece, first[0] + MOVED[0], first[1] + MOVED[1])


def footed(piece, row):
    """A stone that lies on this row, with its foot whole."""
    out, (top, foot) = piece.copy(), WORN
    stones_own = piece[piece[..., :3] @ LUMA > np.array(JOINT[1]) @ LUMA + 10]
    lowest = stones_own[np.argmin(stones_own[:, :3] @ LUMA)]
    part = out[top - row:foot - row]
    part[part[..., :3] @ LUMA < lowest[:3] @ LUMA] = lowest

    return out


def plinth():
    slabs = boxed(of_the_scene(PLINTH), (*SLABS, BACK), PLINTH[:2], SLAB_LIGHT)
    on = laid(boxed(slabs, LEDGE, PLINTH[:2], SLAB_LIGHT, dull=DULL), PLINTH)
    left, past, first = AGAIN
    on[:, left:past] = flip(on[:, first:first + past - left])
    left, top, past, foot = PLACE
    on[top:foot, left:past] = (*BROWN, 255)
    for name, kind, column, row, *longer in OTHERS:
        lay_on(on, footed(stone(name, kind, *longer, lighter=BEHIND), row), column, row)
    on[top:foot, left:past] = shaded(on, (pedestal(),), SHADE)[top:foot, left:past]

    return worn(worn(on, CORNERS, (*JOINT[0], 255)), ROUND, (*BROWN, 255))


def pedestal():
    left, top = OUTLINE[-1][0], OUTLINE[0][1]
    whole = boxed(of_the_scene((left, top, OUTLINE[-1][2], OUTLINE[-1][3])), PARTS, (left, top), LIGHTER, dull=DULL)
    on = screen()
    for x0, y0, x1, y1 in OUTLINE:
        on = lay_on(on, laid(whole[y0 - top:y1 - top, x0 - left:x1 - left], (x0, y0)), 0, 0)

    return worn(on, CHIPS)


if __name__ == '__main__':
    kept('plinth-painted', plinth(), 60, anchor='left')
    kept('pedestal-painted', pedestal(), 40)
