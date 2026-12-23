"""What is seen through the door of the last gate: the night outside, all the way to the sill."""
import numpy as np

from bm_kit_matter import paint, ramp

# the wall's own depth, then the sky from its height to the last light, the woods under it and the way on
DEPTH = ramp('#0f323d', '#174750', '#2b6c70', '#6fb3a5')
NIGHT = ramp('#1d5a6b', '#2b7280', '#4a9590', '#7ab79c', '#aed0a2', '#d3e2ae')
WOODS = ramp('#1a4f5c', '#2a6a72', '#3f8784', '#6db09e', '#a9d8bd', '#e2f5dc')
SKY_FROM = (0, 7, 13, 18, 22, 25)
# the first row of the woods over each column of the opening, and of the ground outside
CROWNS = (22, 20, 19, 20, 23, 24, 22, 17, 16, 18)
GROUND = 30


def room(width, height):
    """`width` columns between the jambs. The wall is three deep at the left, where the night lights its inner edge,
    and three at the right, in its own shade."""
    y, x = np.mgrid[:height, :width]
    out = paint(np.full((height, width), 0.0), DEPTH)
    inner = (x >= 3) & (x < width - 3) & (y >= 3)
    sky = np.searchsorted(SKY_FROM, y - 3, 'right') - 1.0
    # every other pixel of the row before a new tone is that tone already
    early = np.searchsorted(SKY_FROM, y - 2, 'right') - 1.0
    out[inner] = paint(np.where((x + y) % 2 == 0, early, sky), NIGHT)[inner]

    crowns = np.array(CROWNS)[np.clip(x - 3, 0, len(CROWNS) - 1)] + 3
    woods = inner & (y >= crowns)
    out[woods] = paint(np.where(y == crowns, 2.0, np.where((x * 3 + y * 5) % 7 == 0, 1.0, 0.0)), WOODS)[woods]
    trunk = inner & (x == 10) & (y > 21) & (y < GROUND)
    out[trunk] = paint(np.full(y.shape, 1.0), WOODS)[trunk]

    # the way goes on from the sill to the woods, narrower the farther off
    ground = inner & (y >= GROUND)
    way = ground & (np.abs(x - 8 + (height - y) // 5) <= 1 + (y - GROUND) // 3)
    out[ground] = paint(np.where(way, 3.0 + (y > GROUND + 5), 2.0 - (y % 3 == 0)), WOODS)[ground]

    out[(x == 2) & (y >= 4)] = paint(np.where(y % 9 == 0, 1.0, 3.0), DEPTH)[(x == 2) & (y >= 4)]
    out[(x == 1) | ((x == width - 3) & (y >= 4))] = paint(np.full(y.shape, 1.0), DEPTH)[(x == 1) | ((x == width - 3) & (y >= 4))]

    sill = (y >= height - 3) & (x >= 1) & (x < width - 1)
    out[sill] = paint(np.where(y == height - 3, 5.0, 4.0) - (x > width - 4), WOODS)[sill]
    out[(y == 9) & (x == 5)] = (236, 250, 226, 255)

    return out
