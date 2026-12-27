"""The water gate, whole, out of ChatGPT's sheet `gal-tower-parts`: the sister of the door in the court, with the clear evening on
its right edges. Its foot is behind the terrace."""
import numpy as np

from pk_hall_painted_boxes import COPPER, GOLD, in_kinds, off_the_sheet, rimmed
from pk_hall_painted_keep import MOAT, kept
from pk_hall_painted_roof_stones import KINDS
from pk_wall_painted_cut import LUMA

# its box on the sheet, and the offset and the row of the box's first pixel
GATE, FIRST, ROW = (117, 8, 201, 156), 1109, 28
# its stones on the sheet: the leaves of its gable, the lintel and the dark under it, the two posts, the foot
STONES = ((117, 8, 201, 48, 'carved-sand'), (117, 48, 201, 59, 'carved-sand'), (143, 59, 176, 67, 'brown'),
          (120, 59, 145, 73, 'carved-sand'), (172, 59, 198, 73, 'carved-sand'), (124, 72, 143, 123, 'sand'),
          (174, 72, 194, 123, 'sand'), (120, 122, 147, 142, 'carved-sand'), (170, 122, 199, 142, 'carved-sand'),
          (117, 142, 201, 156, 'sand'))
# the left post turns its right side to its sister, not to the sky: up to this column, from this row on
OPENING = (160, 59)
# the shafts of both posts in the picture: their rows, and of each its first column, that of its face, and its last. The dark along
# them is painted ragged; here it is as wide as this, one pixel less where the stone's edge is worn, and the right one has its chip
# on these rows, which is no hole: it is no darker than the shade of the stone
SHAFTS, POSTS, CHIP = (63, 114), ((8, 10, 24), (59, 61, 75)), (82, 88)
WORN = {8: (66, 67, 68, 79, 80, 91, 92, 93, 105, 106), 59: (71, 72, 80, 81, 96, 97, 98, 109, 110)}
# the posts had the same dark stain at the same height: the left one has its own plain rows from a little higher there
STAIN, PLAIN, ACROSS = slice(81, 90), slice(71, 80), slice(16, 24)
# and there the evening does not catch the right edges either; from this row down it is weaker
UNLIT, WEAKER = (54, 55, 70, 71, 72, 84, 85, 86, 87, 99, 110, 111, 112, 113), 92
# a pixel of the face darker than this, so near to an edge, is of that dark, and the stone so many columns farther in is there
SHADE, NEAR, IN = 62, 5, 6


def straight(piece):
    out = piece.copy()
    for row in range(*SHAFTS):
        for first, face, last in POSTS:
            stone, chipped = piece[row, face:last + 1].copy(), face == POSTS[1][1] and CHIP[0] <= row < CHIP[1]
            dark = stone[:, :3] @ LUMA < SHADE
            for at in np.flatnonzero(dark | (stone[:, 3] == 0)):
                if at < NEAR and not chipped:
                    stone[at] = stone[at + IN]
                elif at >= len(stone) - NEAR:
                    stone[at] = stone[at - IN]
                elif chipped:
                    stone[at] = (*KINDS['sand'][2], 255)
            out[row, first - 3:last + 3] = 0
            out[row, first:face] = (*KINDS['sand'][0], 255)
            out[row, face:last + 1] = stone
            if row in WORN[first]:
                out[row, face - 1] = stone[0]
    out[STAIN, ACROSS] = out[PLAIN, ACROSS]

    return out


def gate():
    piece = straight(in_kinds(off_the_sheet(GATE), STONES, GATE[:2]))
    inner = np.zeros(piece.shape[:2], bool)
    inner[OPENING[1] - GATE[1]:, :OPENING[0] - GATE[0]] = True

    left_shaft = np.zeros(piece.shape[:2], bool)
    left_shaft[slice(*SHAFTS), POSTS[0][1]:POSTS[0][2] + 1] = True

    rows = np.arange(len(piece))[:, None]
    unlit, low = np.isin(rows, UNLIT), rows >= WEAKER
    piece = rimmed(piece, True, GOLD, unless=inner | unlit | low)
    piece = rimmed(piece, True, COPPER, unless=inner | unlit | ~low)

    return rimmed(piece, True, COPPER, unless=~left_shaft | unlit)


if __name__ == '__main__':
    kept('water-gate', gate(), 48, camera=FIRST, top=ROW, folder='moat', zone=MOAT)
