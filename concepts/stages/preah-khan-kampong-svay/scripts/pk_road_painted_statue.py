"""The stone elephant on its base (`road/painted-statue`), out of `road-temple` where it stands: the elephant whole, off the sky,
the wood and the field behind it, and the base, eight rows of its plain face lower, without the deck that stands before it there.

    ~/flux3-env/bin/python pk_road_painted_statue.py
"""
import numpy as np

from pk_sheet import onto, palette_of
from pk_wall_painted_cut import LUMA, painting, solid, there_and_back
from pk_wall_painted_save import save

SCENE = 'road-temple'
# rows and columns of the picture: those of the scene
HIGH, WIDE = 176, 120
# the elephant's box, and from this row on, where the field is as warm as it, its legs row by row: the first row, then each
# span's first column and past its last
ELEPHANT, LEGS_FROM = (12, 40, 120, 116), 101
LEGS = ((101, (24, 52), (63, 89)), (110, (23, 53), (62, 90)), (111, (23, 54), (61, 92)), (112, (22, 54), (61, 92)),
        (114, (22, 55), (61, 92)))
# the base's box, the rows of its plain face that go, and the deck before it: its columns, its first row, and the free columns
# of the face, of its foot and of its lit edge that lie behind it instead
BASE, GONE = (2, 116, 115, 183), (132, 140)
DECK, DECK_TOP, FOOT_TOP = (88, 109), 147, 170
FACE_FREE, FOOT_FREE, EDGE, EDGE_ROWS = (73, 88), (66, 87), (105, 109), (133, 147)
# the columns that go left of its upright joint, the joint, and how many go right of it; the joint's width
NARROWER, JOINT_WIDE = (15, 70, 17), 2
# the feet's columns, the rows of the slab's upper edge, and the light of its body in the painting
FEET, EDGE_LIT, BODY = (22, 93), 4, 122
# the honey of old sandstone at noon, dark to light, by the light of the painted one, and how far the stone goes there
HONEY = ((46, 33, 25), (82, 57, 38), (116, 82, 51), (147, 107, 67), (176, 133, 85), (201, 160, 106), (221, 185, 129),
         (238, 212, 158), (247, 232, 190))
HONEY_AT, SHARE = (26, 58, 88, 112, 137, 164, 190, 216, 240), 0.5
COLOURS = 34


def off_the_land(art):
    """Sky, wood and haze have more green than red; the grain between them and a lit edge is grey."""
    red, green, blue = (art[..., channel] for channel in range(3))
    light = art @ LUMA

    return np.where(light > 118, (red > green) & (red - blue > 58), red > 1.12 * green)


def elephant():
    x0, y0, x1, y1 = ELEPHANT
    art = painting(SCENE)[y0:y1, x0:x1]
    own = off_the_land(art)
    for row in range(LEGS_FROM, y1):
        spans = [one[1:] for one in LEGS if one[0] <= row][-1]
        columns = np.arange(x0, x1)
        own[row - y0] = np.any([(columns >= first) & (columns < past) for first, past in spans], 0)

    return np.dstack([art, own * 255.0])


def base():
    """The base, narrower than it is painted: at its upright joint so many columns of each block go, so that its slab ends just past
    the elephant's feet and looks like no ledge."""
    x0, y0, x1, y1 = BASE
    art = painting(SCENE)[:y1].copy()
    first, past = DECK
    art[DECK_TOP:FOOT_TOP, first:past] = art[DECK_TOP:FOOT_TOP, there_and_back(FACE_FREE[1] - FACE_FREE[0], past - first)[::-1]
                                             + FACE_FREE[0]]
    rows = there_and_back(EDGE_ROWS[1] - EDGE_ROWS[0], FOOT_TOP - DECK_TOP) + EDGE_ROWS[0]
    art[DECK_TOP:FOOT_TOP, EDGE[0]:EDGE[1]] = art[rows, EDGE[0]:EDGE[1]]
    art[FOOT_TOP:, first:past] = art[FOOT_TOP:, FOOT_FREE[0]:FOOT_FREE[0] + past - first]
    piece = art[y0:y1, x0:x1]
    own = np.delete(np.dstack([piece, 255.0 * off_the_field(piece)]), slice(GONE[0] - y0, GONE[1] - y0), 0)
    left, joint, right = NARROWER
    own = np.concatenate([own[:, :joint - left - x0], own[:, joint - x0:joint + JOINT_WIDE - x0],
                          own[:, joint + JOINT_WIDE + right - x0:]], 1)

    return unlit(own)


def unlit(piece):
    """Past the feet the slab's upper edge has no row of light: nobody stands there."""
    first, past = (column - BASE[0] - NARROWER[0] for column in FEET)
    columns = np.arange(piece.shape[1])
    rows = np.arange(len(piece))[:, None]
    light, free = piece[..., :3] @ LUMA, (rows < EDGE_LIT) & ((columns < first) | (columns >= past))
    piece[..., :3] *= np.where(free, np.minimum(1, BODY / np.maximum(light, 1)), 1)[..., None]

    return piece


def off_the_field(piece):
    """The base's own outline: the slab, the moulding under it, the face, the two of its foot."""
    x0, y0, *_ = BASE
    own = np.zeros(piece.shape[:2], bool)
    for row, past_row, first, past in ((116, 118, 4, 112), (118, 125, 3, 113), (125, 131, 5, 110), (131, 170, 7, 109),
                                       (170, 174, 5, 112), (174, 183, 3, 113)):
        own[row - y0:past_row - y0, first - x0:past - x0] = True

    return own


def honey(piece):
    """In the tones of old sandstone, each pixel by its own light."""
    light = piece[..., :3] @ LUMA
    warm = np.stack([np.interp(light, HONEY_AT, tone) for tone in np.array(HONEY, float).T], -1)
    out = piece.copy()
    out[..., :3] += (warm - piece[..., :3]) * SHARE
    out[~solid(piece)] = 0

    return onto(out, palette_of([out], COLOURS))


def statue():
    on = np.zeros((HIGH, WIDE, 4))
    for piece, (left, top) in ((base(), (BASE[0] + NARROWER[0], BASE[1])), (elephant(), ELEPHANT[:2])):
        part = on[top:top + piece.shape[0], left:left + piece.shape[1]]
        part[solid(piece)] = piece[solid(piece)][:, :4]

    return honey(on)


if __name__ == '__main__':
    save('painted-statue', statue(), COLOURS, 'road')
