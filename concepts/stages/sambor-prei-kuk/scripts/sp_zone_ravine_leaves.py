"""The near rim's leafy tree (`ravine-near`) grown shut in its fork: through that hole the far roof's dark doorway
showed alone, its two eyes sitting in the tree without the tower round them. Its own sprays of leaves are laid in
behind its boughs, in the shade of the crown over them.
"""
import numpy as np
from scipy import ndimage

from sp_layers_west_kit import image, rgba, turned
from sp_layers_west_mock import drawn_round

# round what has to be shut, on the tree at the size it stands on the rim
FORK = [(29, 23), (44, 19), (51, 27), (50, 37), (45, 42), (43, 47), (38, 49), (30, 45), (25, 37)]
# two of its own sprays, each cut to its leaves
WIDE, SMALL = (5, 19, 33, 36), (51, 45, 67, 56)
# (which, x, y, turned round), from the ones farthest in to the nearest
LAID = [(WIDE, 21, 32, True), (SMALL, 40, 27, True), (SMALL, 38, 35, False), (WIDE, 19, 22, False)]
# the dark behind them, and the crown's shade on them
INSIDE = np.array([(62, 66, 48), (78, 80, 50)], float)
SHADED = np.array([0.84, 0.88, 0.94])


def leaves_of(values, box):
    """without its wood, nor the pale pixels where the sky was behind its edge"""
    left, top, right, bottom = box
    cut = values[top:bottom, left:right].copy()
    cut[(cut[..., 1] < cut[..., 2] + 24) | (cut[..., 0] < cut[..., 2])] = 0
    cut[..., :3] *= SHADED

    return cut


def grown_shut(picture):
    values = rgba(picture)
    solid = values[..., 3] > 0
    hole = drawn_round(FORK, (picture.width, picture.height)) & ~solid
    rows, columns = np.indices(hole.shape)

    out = values.copy()
    out[hole, :3] = INSIDE[((rows // 2 + columns // 4) % 3 == 0).astype(int)][hole]
    out[hole, 3] = 255

    # their tips reach out of it by a pixel or two, into the sky and over the boughs
    near = ndimage.binary_dilation(hole, np.ones((3, 3)), iterations=1) | (ndimage.binary_dilation(hole, np.ones((5, 5))) & ~solid)
    for box, x, y, over in LAID:
        spray = leaves_of(values, box)
        spray = rgba(turned(image(spray))) if over else spray
        for row, column in np.argwhere(spray[..., 3] > 0):
            if near[y + row, x + column]:
                out[y + row, x + column] = spray[row, column]

    return image(out)
