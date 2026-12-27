"""The two sugar palms in the dry field past the bridge (`road/painted-tall-palms`): two of the four of `palms-tall`, whole, each as it
is painted. They are painted in the teal of the wood on the horizon; here they stand much nearer, so the crown is green with that haze
in it, the trunk dun and the grass at the foot dry. The far one stands higher up in the field and has more of the haze. No foot ends in
the level line it is painted with: before the near one lies the straw that `road-bridge-parts` has at the feet of its own palms, before
the far one stand two tufts of other palms of its sheet, no two of one height.

    ~/flux3-env/bin/python pk_road_painted_palms.py
"""
import numpy as np

from pk_road_painted_own import off_the_key, own
from pk_road_painted_stones import toned
from pk_sheet import keyed
from pk_wall_painted_cut import LUMA, flip, lay_on, solid
from pk_wall_painted_save import save
from pk_wall_painted_stones import parts

SHEET, STRAW_SHEET = 'palms-tall', 'road-bridge-parts'
WIDE, HIGH = 107, 119
# the light at which one of the painting's five tones goes over into the next, and what they are here, dark to light
BREAKS = (78, 92, 110, 126)
GRASS = ((132, 98, 56), (160, 118, 64), (184, 138, 76), (206, 160, 92), (226, 180, 104))
# each palm: its box, the row where its trunk begins, the tones of its crown and those of its trunk
NEAR = ((110, 41, 152, 156), 39, ((44, 84, 66), (54, 98, 74), (76, 114, 80), (98, 132, 88), (122, 150, 98)),
        ((86, 76, 60), (104, 92, 70), (126, 110, 82), (150, 130, 94), (172, 150, 108)))
FAR = ((160, 54, 195, 156), 33, ((56, 104, 88), (64, 114, 94), (84, 130, 102), (106, 146, 110), (126, 160, 118)),
       ((112, 102, 80), (126, 114, 86), (144, 128, 94), (164, 146, 106), (182, 162, 118)))
# the rows at a palm's foot in which its grass stands
GRASS_ROWS = 16
# in so many of its last rows the far palm's grass hangs on to its trunk: only what is between these columns is root there
ROOT_ROWS, ROOTS = 7, (10, 24)
# the tufts before its foot: the box of each, whether it is turned over, its first column and the row past its last one
TUFTS = (((138, 144, 148, 156), True, 71, 103), ((90, 149, 98, 156), False, 92, 104))
# the straw between two trunks of its sheet
LONG, STRAW_ROWS = (38, 55), (220, 227)
STRAW, STRAW_AT = ((148, 106, 56), (176, 128, 66), (200, 150, 80), (226, 180, 104)), (84, 108, 138, 172)


def trunk_of(mask, neck):
    """From the neck down, in each row what goes on from the row over it: neither the dry leaves beside it nor the grass."""
    out = np.zeros_like(mask)
    first = parts(mask[neck:neck + 1])[0]
    out[neck] = first == np.bincount(first[first > 0]).argmax()
    for row in range(neck + 1, len(mask)):
        number = parts(mask[row:row + 1])[0]
        out[row] = np.isin(number, np.unique(number[out[row - 1] & mask[row]]))

    return out


def cut(box):
    """A piece of the sheet, and which of the five tones each of its pixels has."""
    x0, y0, x1, y1 = box
    piece = keyed(own(SHEET)[y0:y1, x0:x1])

    return piece * solid(piece)[..., None], np.searchsorted(BREAKS, piece[..., :3] @ LUMA)


def tuft(box, turned_over):
    piece, tone = cut(box)
    piece[..., :3] = np.array(GRASS, float)[tone] * solid(piece)[..., None]

    return flip(piece) if turned_over else piece


def palm(box, neck, crown, trunk, roots=None):
    piece, tone = cut(box)
    mask = solid(piece)
    wood = trunk_of(mask, neck)
    if roots:
        wood[-ROOT_ROWS:, :roots[0]] = wood[-ROOT_ROWS:, roots[1]:] = False

    piece[..., :3] = np.array(crown, float)[tone]
    piece[-GRASS_ROWS:, :, :3] = np.array(GRASS, float)[tone[-GRASS_ROWS:]]
    piece[..., :3] = np.where(wood[..., None], np.array(trunk, float)[tone], piece[..., :3])

    return piece * mask[..., None]


def straw(*columns):
    return toned(off_the_key(STRAW_SHEET, (columns[0], STRAW_ROWS[0], columns[1], STRAW_ROWS[1])), STRAW, STRAW_AT)


def palms():
    on = np.zeros((HIGH, WIDE, 4))
    lay_on(on, palm(*FAR, ROOTS), 71, 0)
    for box, turned_over, column, past in TUFTS:
        piece = tuft(box, turned_over)
        lay_on(on, piece, column, past - len(piece))
    lay_on(on, palm(*NEAR), 0, 4)
    lay_on(on, straw(*LONG), 6, 112)

    return on


if __name__ == '__main__':
    save('painted-tall-palms', palms(), 32, 'road')
