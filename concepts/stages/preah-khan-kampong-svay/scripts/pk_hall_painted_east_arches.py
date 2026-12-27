"""The two low arches of the court, each with its whole ring out of `gal-court-parts`: every stone lies where it is painted, a few
columns farther out than the one over it, with its own dark joint and its dark side to the water. Only the opening is wider, as the
game's are: the two halves of a ring stand that much farther apart."""
import numpy as np

from pk_hall_painted_east_tones import in_tones
from pk_hall_painted_roof_lay import shaded
from pk_hall_painted_roof_stones import largest, retoned
from pk_sheet import keyed
from pk_wall_painted_cut import LUMA, painting, solid

# of each arch: the row its opening begins at; and for either side how far the painting is moved, by columns and rows, and the
# boxes of its stones with their joints, from the top
ARCHES = (
    (158, (532, 134, ((198, 24, 209, 31), (194, 31, 205, 37), (191, 37, 202, 43), (187, 43, 198, 53), (185, 53, 197, 63),
                      (185, 63, 197, 72))),
     (542, 134, ((223, 24, 235, 31), (227, 31, 239, 37), (230, 37, 242, 45), (233, 45, 246, 53), (234, 53, 246, 63),
                 (234, 63, 247, 72)))),
    (163, (656, 51, ((175, 112, 183, 119), (172, 119, 181, 126), (171, 126, 179, 134), (170, 134, 179, 144), (170, 144, 179, 151))),
     (667, 51, ((192, 112, 200, 119), (194, 119, 202, 126), (195, 126, 203, 134), (195, 134, 203, 144), (195, 144, 203, 151)))),
)
# the ring in two quiet colours, and the darker of them half a tone lighter than it is painted, or its stones would be lost before
# the water
KINDS, LIFTED = ('sand', 'brown', 'sand', 'umber', 'sand', 'brown'), 0.5
# darker than this, or than so much of a stone's own light, is the joint
JOINT_LIGHT, OWN = 34, 0.68


def stone(box, kind, dimmed):
    x0, y0, x1, y1 = box
    piece = keyed(painting('gal-court-parts')[y0:y1, x0:x1])
    light = np.where(solid(piece), piece[..., :3] @ LUMA, 0)
    middle = np.median(light[light > JOINT_LIGHT])
    own = largest(np.pad(light > max(JOINT_LIGHT, OWN * middle), 3))[3:-3, 3:-3]
    piece = in_tones(piece, own.astype(int), (kind,))
    if kind != KINDS[0]:
        piece = retoned(piece, own, lambda tone: tone + LIFTED)

    return shaded(retoned(piece, own, lambda tone: max(tone - 0.5, 0)), 3) if dimmed else piece


def span(under, sides, shape, corner):
    """What a whole ring takes, from its outer edge to the other."""
    left, top = corner
    on = np.zeros(shape, bool)
    for (_x0, y0, *_), (_x, _y, _past, y1), first, past in (
            (near, near, near[0] + sides[0][0], far[2] + sides[1][0]) for near, far in zip(sides[0][2], sides[1][2])):
        rows = slice(max(y0 + sides[0][1], under) - top, y1 + sides[0][1] - top)
        on[rows, first - left:past - left] = True

    return on


def arched(on, corner, wet):
    """`on`: the wall without its openings, `corner`: the offset and the row of its first pixel, `wet`: the first row in the water's
    shade."""
    out, (left, top) = on.copy(), corner
    for under, *sides in ARCHES:
        out[span(under, sides, on.shape[:2], corner)] = 0
        for across, down, boxes in sides:
            for (x0, y0, x1, y1), kind in zip(boxes, KINDS):
                piece = stone((x0, y0, x1, y1), kind, y0 + down >= wet)
                row = y0 + down - top
                part = out[row:row + len(piece), x0 + across - left:x1 + across - left]
                own = solid(piece)[:len(part)]
                part[own] = piece[:len(part)][own]

    return out
