"""The corner pictures of a tile set without the wall over their stones. A step of 16 is no taller than its own slab, so
that wall would lie over the slab as a dark square; the wall's own tiles go down to the floor behind the stones anyway.

    from pk_corner import low_corners
"""
from PIL import Image

# of a 16 pixel tile: two tiles wide, for the floor to the left and to the right, and where the stones begin
WIDE, STONES_FROM = 62, 12
# the dark between the two stones, which would lie over the slab of a step of 8
BETWEEN = 26, 41


def low_corners(corner):
    unit = corner.height // 32
    out = corner.copy()
    out.paste((0, 0, 0, 0), (0, 0, WIDE * unit, STONES_FROM * unit))
    out.paste((0, 0, 0, 0), (BETWEEN[0] * unit, 0, BETWEEN[1] * unit, corner.height))

    return out
