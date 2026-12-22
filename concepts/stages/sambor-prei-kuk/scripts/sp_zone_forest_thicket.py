"""What stands past the last trunk of the Dry Forest's middle row (`forest-mid.png`, sp_layers_west_forest.py)."""
import numpy as np
from scipy import ndimage

from sp_layers_west_kit import crumbled, image, piece, rgba

# the light at the back of the wood, and the air between its trunks
GLOW, AIR = (240, 224, 180), (206, 196, 164)
# the clump's own dim leaves, seen between its lit ones
INNER = [(186, 160, 120), (170, 146, 112), (198, 174, 132)]
# columns of the clump the wood itself still stands behind: there only its own leaves are drawn
BEFORE_WOOD = 34


def behind_the_last_trunk():
    """a bamboo clump in the wood's own pale light, close past its last great trunk: as a nearer trunk slides by, the
    join between the two shows this and never a line of open sky"""
    clump = piece('forest-mid', (617, 1, 974, 672))
    values = rgba(clump)
    solid = values[..., 3] > 0

    # its small gaps are closed by leaves farther in, in the shape the clump has: a slab of air ends on a rule
    disc = np.hypot(*np.mgrid[-4:5, -4:5]) <= 4
    closed = ndimage.binary_closing(np.pad(solid, 6), disc)[6:-6, 6:-6]
    between = closed & ~solid
    between[:, :BEFORE_WOOD] = False

    values[solid, :3] = values[solid, :3] * 0.5 + np.array(GLOW) * 0.46
    ys, xs = np.nonzero(between)
    values[ys, xs] = [(*INNER[(x // 2 + y // 3) % 3], 255) for y, x in zip(ys, xs)]

    return crumbled(image(values), 9)
