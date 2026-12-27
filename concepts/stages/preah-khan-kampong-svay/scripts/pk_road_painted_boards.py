"""The boards of the timber gate on the dike, each a whole one of the paintings in the grey timber of `road-temple`: those of the
shut wings, those of the struck ones, and the loose ones that fly."""
import numpy as np

from pk_road_painted_stones import toned
from pk_wall_painted_cut import LUMA, cut, flip, keyed

SHEET, STRUCK = 'road-temple-parts', (316, 8, 374, 64)
# the loose boards of the sheet, from the left
LOOSE = ((140, 115, 154, 149), (156, 110, 171, 144), (173, 104, 188, 140), (190, 99, 205, 135), (206, 95, 223, 130),
         (223, 91, 241, 125))
# the two wings where they stand shut in the scene, and the rows of their plain boards that go, so that the sky is over them
SCENE, SHUT, GONE = 'road-temple', (224, 58, 286, 113), (104, 109)
# their boards from the left, each from its first column to past its last, with its joint
BOARDS = ((224, 231), (231, 236), (236, 246), (246, 254), (254, 264), (264, 272), (272, 286))
# the four boards of the struck wings: from the row given on, the next one begins at that column
NEXT = (((0, 17), (33, 16), (40, 15)), ((0, 33), (12, 32), (20, 31), (26, 30), (32, 29), (37, 28), (41, 27), (43, 26), (50, 25)),
        ((0, 46), (50, 38)))
LAST_FROM = 46
# the boards that fly: the number of a loose one, whether it is turned over, and how many rows shorter it is, with the columns
# that it leans in those
FLYING = ((0, False, 0, 0), (1, True, 12, 2), (2, False, 12, 2), (3, True, 0, 0), (4, False, 0, 0), (5, True, 10, 2))
# old timber at noon, dark to light, by the light of the sheet's; the ropes keep their straw
TIMBER = ((40, 28, 23), (70, 47, 34), (98, 66, 45), (124, 84, 57), (149, 105, 71), (174, 130, 88), (201, 160, 112),
          (231, 200, 148))
TIMBER_AT = (36, 56, 80, 104, 120, 134, 152, 190)
# the same by the light of the scene's, and as light as this is the cloud behind it
SCENE_AT, SKY = (30, 46, 64, 84, 100, 116, 134, 170), 196


def timber(box):
    return toned(keyed(SHEET, box), TIMBER, TIMBER_AT)


def of_the_scene(box):
    """Timber that stands before the sky, or before the field when it fills its box."""
    return toned(cut(SCENE, box, lambda piece: piece @ LUMA < SKY), TIMBER, SCENE_AT)


def boards_shut():
    """The boards of the shut wings, each whole, with its column among them."""
    x0, y0, x1, y1 = SHUT
    whole = np.delete(of_the_scene(SHUT), slice(GONE[0] - y0, GONE[1] - y0), 0)

    return [(whole[:, left - x0:past - x0], left - x0) for left, past in BOARDS]


def boards_struck():
    """The boards of the struck wings, each whole: the edge of one that leans is followed row by row."""
    wings = timber(STRUCK)
    rows, columns = np.arange(wings.shape[0]), np.arange(wings.shape[1])
    edges = [np.zeros(len(rows), int)]
    for steps in NEXT:
        first, column = np.array(steps).T
        edges.append(column[np.searchsorted(first, rows, 'right') - 1])
    begins = [*edges[:3], np.full(len(rows), LAST_FROM)]
    ends = [*edges[1:], np.full(len(rows), len(columns))]

    return [wings * ((columns >= begin[:, None]) & (columns < end[:, None]))[..., None] for begin, end in zip(begins, ends)]


def flying(number):
    """A loose board; a shorter one lacks some rows of its middle, and what is under them follows its lean."""
    loose, mirrored, gone, lean = FLYING[number]
    piece = timber(LOOSE[loose])
    if gone:
        middle = len(piece) // 2
        low = np.zeros((len(piece) - middle - gone, *piece.shape[1:]))
        low[:, lean:] = piece[middle + gone:, :-lean]
        piece = np.concatenate([piece[:middle], low])

    return flip(piece) if mirrored else piece
