"""The low road past the last tower and the terrace of the water gate, out of whole stones of ChatGPT's scene `gal-last-tower`, and
two step stones of its sheet. They are laid into the picture of the near quay, whose own
stones begin again at offset 1248: `pk_moat_painted_near_quay.py` begins with it, and the game shows only what that makes."""
import numpy as np
from PIL import Image

from pk_hall_painted_boxes import SCENE, SHEET, stone_of
from pk_hall_painted_drain import MOAT, OLD, drained
from pk_hall_painted_keep import SCREEN, floor_at, tinted
from pk_hall_painted_roof_stones import JOINT
from pk_sheet import onto, palette_of, picture_of
from pk_wall_painted_cut import flip, lay_on
from pk_wall_painted_fitted import fitted
from pk_wall_painted_save import written

# the picture's first offset and row, from where to where it is new, and the drain's mouth: its columns, and its rows down to the pool's
FIRST, TOP, NEW, MOUTH = 932, 159, (944, 1248), (1141, 1184, 176, 197)
# the sun along what the feet stand on; blocks have a half tone less light, those under the water four
SUN, SHADE, SUNKEN = 10, 1, 4
# slabs from the left: (box in the scene with the joint at its right, kind, so many columns wider)
ROAD = (((116, 173, 138, 182), 'sand', -1), ((138, 173, 168, 182), 'umber', -2), ((57, 173, 69, 182), 'brown', 0),
        ((86, 173, 116, 182), 'sand', -1), ((168, 173, 189, 182), 'brown', 0))
TERRACE = (((221, 153, 239, 162), 'sand', 0), ((239, 153, 260, 162), 'brown', 0), ((5, 153, 23, 162), 'sand', -2),
           ((274, 153, 300, 162), 'umber', 0), ((260, 153, 274, 162), 'sand', 0), ((300, 153, 315, 162), 'brown', 0),
           ((315, 153, 333, 162), 'sand', 0))
# blocks, the hindmost first: (box in the scene, kind, offset, row, so many columns wider, rows higher)
FRONT = (
    ((67, 182, 90, 191), 'rust', 945, 190), ((101, 182, 124, 191), 'umber', 968, 190), ((124, 182, 150, 191), 'brown', 991, 190),
    ((150, 182, 189, 191), 'umber', 1017, 190), ((190, 175, 219, 191), 'umber', 1056, 184),
    ((207, 169, 219, 176), 'brown', 1073, 176, 3), ((11, 168, 24, 181), 'rust', 1089, 169, 1, 2),
    ((33, 175, 56, 191), 'brown', 1086, 183), ((223, 162, 244, 180), 'umber', 1103, 168, 4),
    ((220, 180, 244, 191), 'sand', 1109, 186, -5), ((306, 162, 331, 174), 'wine', 1196, 168),
    ((308, 174, 335, 191), 'umber', 1197, 180), ((90, 182, 101, 191), 'brown', 1223, 180, -2), ((7, 181, 32, 191), 'brown', 1223, 190),
    ((248, 164, 305, 172), 'sand', 1130, 168, 7), ((244, 172, 257, 191), 'sand', 1128, 177), ((295, 172, 308, 191), 'sand', 1184, 177),
)
# under the water, turned over
LONG, BROAD, SQUARE = (190, 175, 219, 191), (308, 174, 335, 191), (33, 175, 56, 191)
DEEP = ((LONG, 'umber', 945, 200), (BROAD, 'brown', 974, 199), (SQUARE, 'umber', 1001, 200), (LONG, 'brown', 1024, 200),
        (BROAD, 'umber', 1053, 200), (SQUARE, 'brown', 1080, 201), (LONG, 'umber', 1102, 198),
        ((244, 172, 257, 191), 'sand', 1128, 197), ((150, 182, 189, 191), 'umber', 1139, 200, 6), ((150, 182, 189, 191), 'brown', 1139, 209, 6),
        ((295, 172, 308, 191), 'sand', 1184, 197), (LONG, 'umber', 1197, 199), (SQUARE, 'brown', 1225, 200))
# the steps: a stone of the scene, or of the sheet
STEPS = ((SCENE, (188, 167, 206, 175), 'sand', 1055, 175, SUN), (SCENE, (203, 160, 222, 168), 'sand', 1071, 167, SUN),
         (SHEET, (288, 63, 306, 76), 'sand', 1215, 167, SUN), (SHEET, (320, 63, 337, 76), 'umber', 1231, 175, SUN))


def notched(slab):
    """The joint at a slab's right end is as dark as the others, and its corners are worn: the row over the feet's is open there."""
    out = slab.copy()
    out[:, -1] = (*JOINT[1], 255)
    out[0, [0, -1]] = 0

    return out


def slabs(on, row, first, stones):
    for box, kind, wider in stones:
        slab = notched(fitted(stone_of(SCENE, box, kind, 0, SUN), wider))
        lay_on(on, slab, first - FIRST, row)
        first += slab.shape[1]


def filled():
    """The dark between the stones, from the row the feet stand on down."""
    on = np.zeros((SCREEN[0], 412, 4))
    for offset in range(*NEW):
        on[floor_at(offset):, offset - FIRST] = (*JOINT[0], 255)

    return on


def quay():
    on = filled()
    for box, kind, offset, row, *wider in DEEP:
        lay_on(on, flip(fitted(stone_of(SCENE, box, kind, SUNKEN), *wider)), offset - FIRST, row)
    for box, kind, offset, row, *longer in FRONT:
        lay_on(on, fitted(stone_of(SCENE, box, kind, SHADE), *longer), offset - FIRST, row)
    slabs(on, 183, 944, ROAD)
    slabs(on, 159, 1088, TERRACE)
    for sheet, box, kind, offset, row, sun in STEPS:
        stone = stone_of(sheet, box, kind, 0, sun)
        stone[0, [0, -1]] = 0
        lay_on(on, stone, offset - FIRST, row)
    first, past, row, sill = MOUTH
    on[row:sill, first - FIRST:past - FIRST] = 0
    on[:, NEW[1] - FIRST:] = 0

    return on[TOP:]


def main():
    new = quay()
    done = onto(new, palette_of([new], 48))
    if tinted(done).any():
        raise SystemExit('near-quay: magenta or purple')

    old = np.zeros_like(done)
    old[1:] = np.array(Image.open(OLD / 'near-quay.png').convert('RGBA'))
    old[:, :NEW[1] - FIRST] = 0
    written(picture_of(lay_on(old, done, 0, 0)), MOAT / 'near-quay.png')
    drained()


if __name__ == '__main__':
    main()
