"""The last tower of the Fallen Galleries, closed on the column where the two skies change, with its false door and the empty block
before it, out of ChatGPT's sheet `gal-tower-parts`; and three of the wall's painted oil cups, which stand on that block.

Its foot slab is left out: before the road it would be one more step. So the tower stands so much lower, on the road itself, and a
course of other stones of the same sheet goes in under its topmost cornice."""
import numpy as np
from PIL import Image

from pk_hall_painted_boxes import COPPER, GOLD, SCENE, SHEET, in_kinds, off_the_sheet, rimmed, stone_of
from pk_hall_painted_keep import SCREEN, kept
from pk_hall_painted_roof_stones import JOINT
from pk_sheet import OUT as GAME
from pk_wall_painted_cut import beside, flip, lay_on
from pk_wall_painted_fitted import fitted

# the tower down to the foot of its pilasters: its box on the sheet, and the offset of the sheet's first column
TOWER, FIRST = (8, 8, 104, 184), 976
# its stones from joint to joint, as they lie on the sheet: the mouldings, and each storey from the top down
MOULDINGS = ((31, 8, 41, 17, 'carved-umber'), (41, 8, 84, 17, 'carved-sand'), (23, 28, 91, 38, 'carved-sand', 7),
             (17, 58, 97, 68, 'carved-sand', 7), (13, 90, 101, 100, 'carved-sand', 7))
UPPER = ((30, 17, 37, 28, 'brown'), (37, 17, 53, 22, 'umber'), (37, 22, 53, 28, 'brown'), (53, 17, 66, 28, 'sand'),
         (66, 17, 75, 28, 'umber'), (75, 17, 84, 28, 'rust'))
HIGH = ((25, 38, 35, 46, 'umber'), (25, 46, 35, 58, 'brown'), (35, 38, 58, 58, 'umber'), (50, 53, 58, 58, 'brown'),
        (58, 38, 73, 44, 'brown'), (58, 44, 79, 58, 'sand'), (73, 38, 89, 46, 'umber'), (79, 46, 89, 58, 'rust'))
LOW = ((20, 68, 33, 77, 'umber'), (33, 68, 41, 76, 'brown'), (17, 77, 29, 90, 'umber'), (29, 76, 41, 90, 'brown'),
       (41, 68, 66, 90, 'rust'), (55, 84, 66, 90, 'umber'), (65, 68, 80, 74, 'brown'), (65, 74, 85, 90, 'sand'),
       (79, 68, 95, 77, 'umber'), (85, 77, 95, 90, 'brown'))
WALL = ((15, 100, 23, 113, 'brown'), (23, 100, 30, 113, 'umber'), (88, 100, 99, 110, 'umber'),
        (13, 113, 26, 133, 'rust'), (26, 113, 33, 133, 'brown'), (11, 133, 20, 151, 'umber'), (19, 133, 33, 151, 'brown', 6),
        (9, 151, 18, 170, 'brown'), (14, 151, 26, 170, 'umber'), (26, 151, 33, 170, 'brown'), (9, 170, 21, 184, 'umber'),
        (21, 170, 31, 184, 'brown'), (85, 110, 92, 127, 'brown'), (91, 110, 101, 127, 'umber'), (85, 127, 102, 146, 'wine'),
        (85, 146, 92, 170, 'umber'), (91, 146, 103, 170, 'brown'), (87, 170, 103, 184, 'umber'))
DOOR = ((42, 111, 57, 184, 'umber'), (61, 111, 75, 184, 'umber'), (55, 111, 62, 159, 'sand'), (29, 100, 88, 112, 'carved-sand'),
        (31, 111, 43, 170, 'sand'), (74, 111, 86, 170, 'sand'), (31, 111, 43, 117, 'carved-sand'), (73, 111, 87, 117, 'carved-sand'),
        (29, 169, 44, 184, 'carved-sand'), (73, 169, 88, 184, 'carved-sand'),
        (46, 158, 71, 184, 'umber'))
# worn leaves on the ends of the cornices, which lie over the storeys
LEAVES = ((24, 21, 33, 28), (81, 22, 89, 28), (18, 52, 27, 58), (87, 52, 95, 58), (91, 84, 99, 90))
# the block before the door has a slab on it and a foot, each a pixel wider on both sides: (coping stones of the sheet, kind, so
# many columns wider, column and row on the tower's own sheet, light). A corner of the slab is worn, and one of the foot
ALTAR = (((273, 9, 306, 16), 'sand', -6, 45, 157, 0), ((240, 9, 260, 16), 'brown', 7, 45, 178, 1))
WORN = ((157, 71), (157, 70), (158, 71), (178, 45), (178, 46), (179, 45))
# this storey is the lower one's twin: it is turned over
TURNED = (25, 38, 89, 58)
# the course that goes in: its stones on the sheet, so many rows lower, and the row it lies on
COURSE, COURSE_ROW, FLATTER = ((215, 86, 228, 97, 'brown'), (253, 73, 274, 84, 'umber'), (233, 73, 251, 84, 'brown')), 10, -4
# the carved band over the door: the sheet's is a row of uneven marks that could be read as letters, so one whole petal of the tower
# in the scene stands there seven times, with the dark beside it between them: their boxes, and where the band begins
PETAL, BESIDE, PETALS, BAND_AT = (176, 95, 183, 104), (144, 95, 145, 104), 7, (30, 99)
BAND = (117, 94, 188, 107)
# the first step of the road leans on the foot of the right pilaster: the joint over it and at its left, round the step's worn corner,
# with one chip off the foot, (row, first column, past the last)
STEP_JOINT = ((174, 80, 87), (175, 78, 80), *((row, 78, 79) for row in range(176, 183)), (179, 77, 79), (180, 77, 79))
# three of the four cups, their columns, and the offset and the row of the first: they stand on the block's upper edge
CUPS, CUPS_AT = (0, 22), (1023, 151)


def dimmer(row):
    """The upper storeys have a step less light, or the tower would win over the gate."""
    return 1 if row < 58 else 0


def petals():
    band = stone_of(SCENE, BAND, 'carved-sand', 0, 7)
    petal, gap = (band[y0 - BAND[1]:y1 - BAND[1], x0 - BAND[0]:x1 - BAND[0]] for x0, y0, x1, y1 in (PETAL, BESIDE))

    return beside(gap, *[petal, gap] * PETALS)


def altar(piece):
    left, top = TOWER[:2]
    before = piece.copy()
    for box, kind, wider, column, row, dim in ALTAR:
        slab = fitted(stone_of(SHEET, box, kind, dim), wider)[:TOWER[3] - row]
        lay_on(piece, slab, column - left, row - top)
    for row, column in WORN:
        piece[row - top, column - left] = before[row - top, column - left]

    return piece


def tower():
    left, top = TOWER[:2]
    piece = in_kinds(off_the_sheet(TOWER), (*MOULDINGS, *UPPER, *HIGH, *LOW, *WALL, *DOOR), (left, top), dimmer)
    x0, y0, x1, y1 = TURNED
    storey = slice(y0 - top, y1 - top), slice(x0 - left, x1 - left)
    piece[storey] = flip(piece[storey])
    for box in LEAVES:
        lay_on(piece, stone_of(SHEET, box, 'sand', dimmer(box[1])), box[0] - left, box[1] - top)

    return altar(piece)


def standing():
    """On the screen's own rows."""
    piece, on = tower(), np.zeros(SCREEN)
    left, top = TOWER[:2]
    crown = 17 - top
    lay_on(on, piece[:crown], left, 0)
    lay_on(on, piece[crown:], left, 17)
    on[crown:17, 32:83] = (*JOINT[0], 255)
    column = 32
    for *box, kind in COURSE:
        stone = fitted(stone_of(SHEET, box, kind, 1), 0, FLATTER)
        lay_on(on, stone, column, COURSE_ROW)
        column += stone.shape[1]
    lay_on(on, petals(), *BAND_AT)
    for row, first, past in STEP_JOINT:
        on[row, first:past] = (*JOINT[1], 255)

    return on


def cups():
    """Their flames are painted in three states."""
    out = []
    for beat in range(3):
        on = np.zeros(SCREEN)
        lamps = np.array(Image.open(GAME / 'wall' / f'painted-lamps-{beat}.png').convert('RGBA')).astype(float)
        out.append(lay_on(on, lamps[:, slice(*CUPS)], CUPS_AT[0] - FIRST, CUPS_AT[1]))

    return out


if __name__ == '__main__':
    kept('last-tower', rimmed(rimmed(standing(), False, COPPER), True, GOLD), 48, camera=FIRST)
    frames = cups()
    for beat, frame in enumerate(frames):
        kept(f'cups-three-{beat}', frame, 16, frames, camera=FIRST)
