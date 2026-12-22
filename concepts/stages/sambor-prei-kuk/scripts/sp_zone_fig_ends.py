"""Where the Fig Ruin's great roots end, so none is cut off:

    decks/sp-root-bridge-96   the great root over the pit, with fingers over the paving at its left bank and
                              down the step at its right one: 20 w past the old picture on either side

    python3 sp_zone_fig_ends.py [--look]
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_decks import root_bridge
from sp_dress_kit import dice, folded, save
from sp_zone_fig_draw import blank, looked, only_looking, root

PAST = 20
BRIDGE = [(172, 170, 144), (144, 144, 120), (114, 118, 94), (80, 96, 88), (56, 60, 56)]
# (x, y, radius) down each finger, x from the grown picture's left edge; row 2 is the paving at the left
# bank and row 18 the lower paving at the right one; what lies behind comes first
LEFT = [
    [(36, 15, 3.4), (28, 19, 2.6), (24, 27, 1.8), (25, 34, 1.2), (22, 41, 0.7)],
    [(34, 9, 5), (22, 10, 3.6), (14, 14, 2.4), (12, 20, 1.6), (9, 24, 1.1), (9, 30, 0.7)],
    [(15, 12, 1.8), (7, 11, 1.4), (4, 15, 1), (4, 20, 0.7)],
    [(36, 7, 5), (24, 5, 3.4), (13, 4, 2.3), (5, 4, 1.5), (0, 5, 0.8)],
]
RIGHT = [
    [(110, 13, 5), (119, 21, 2.8), (121, 28, 1.8), (118, 35, 1.1), (119, 42, 0.7)],
    [(108, 7, 6), (120, 10, 4.6), (127, 17, 3), (129, 24, 1.9), (134, 29, 1.2), (133, 36, 0.7)],
    [(112, 6, 5), (122, 8, 4), (130, 14, 2.8), (137, 17, 1.8), (143, 18, 0.9)],
]


def bridge():
    span, _ = root_bridge(96)
    old = np.asarray(span)
    out = blank(old.shape[1] + 2 * PAST, old.shape[0])
    rng = dice('root-bridge-ends')
    for points in [*LEFT, *RIGHT]:
        root(out, points, rng, BRIDGE)

    # the old root's own body lies over where the fingers leave it, on a line no two rows share
    for y, row in enumerate(old):
        left, right = 7 + int(3 * np.sin(y * 1.1) + rng.integers(0, 4)), 7 + int(3 * np.sin(y * 0.9 + 2) + rng.integers(0, 4))
        solid = np.nonzero(row[:, 3])[0]
        for x in solid[(solid >= left) & (solid < old.shape[1] - right)]:
            out[y, x + PAST] = row[x]

    # what the cut left of the old root's own fingers, in ones and twos
    marks, _ = ndimage.label(out[..., 3], np.ones((3, 3)))
    sizes = np.bincount(marks.ravel())
    out[sizes[marks] < 6] = 0

    return folded(Image.fromarray(out, 'RGBA'), 18)


def main():
    made = {'sp-root-bridge-96': bridge()}
    looked(made, 8)
    if not only_looking():
        for name, image in made.items():
            save(image, name, 'decks')

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
