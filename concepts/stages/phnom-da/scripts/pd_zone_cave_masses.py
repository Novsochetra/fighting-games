"""Rock of the play plane in any shape: the cave kit's own stones on the world's columns and rows, so a
piece runs on from the tiles beside it, turned at its edges as the kit turns them."""
import numpy as np

from pd_art import BACKDROPS
from pd_kit_cave import CREAM, ROCK, WARM
from pd_kit_drips import spikes
from pd_kit_matter import paint
from pd_zone_cave_rock import skin
from PIL import Image

ZONE = 6108
OUTLINE = ROCK[0]


def stones(left, top, size):
    """The kit's wall under a piece whose left edge is at the zone's offset `left`, its top on row `top`."""
    fill = np.asarray(Image.open(BACKDROPS / 'fill-pd-cave.png').convert('RGB')).astype(float)
    y, x = np.mgrid[0:size[1], 0:size[0]]

    return fill[(y + top) % fill.shape[0], (x + left + ZONE) % fill.shape[1]]


def reach(solid, axis, step, most):
    """How many rock pixels lie between each and the air on one side, `most` at the most."""
    near = np.zeros(solid.shape)
    still = solid.copy()
    for far in range(1, most + 1):
        moved = np.roll(solid, -step * far, axis)
        edge = [slice(None), slice(None)]
        edge[axis] = slice(-far, None) if step > 0 else slice(0, far)
        moved[tuple(edge)] = True
        still &= moved
        near[still] = far

    return np.where(solid, near, 0)


def turned(colours, solid, light=1.0):
    """Lit on its left and upper edges, dark on its right and under, a dark line where it ends there."""
    left, over = reach(solid, 1, -1, 5), reach(solid, 0, -1, 4)
    right, under = reach(solid, 1, 1, 9), reach(solid, 0, 1, 8)
    share = light + 0.34 * (left < 2) + 0.12 * (left < 4) + 0.26 * (over < 1) - 0.42 * (1 - right / 9) - 0.36 * (1 - under / 8)
    out = colours * share[..., None]
    out[(right < 1) | (under < 1)] = OUTLINE

    return snapped(out, solid)


def snapped(colours, solid):
    """Onto the kit's own colours."""
    table = np.unique(np.concatenate([ROCK, WARM]), axis=0)
    pixels = np.zeros(solid.shape + (4,))
    mine = colours[solid]
    pixels[solid, :3] = table[np.abs(mine[:, None] - table[None]).sum(-1).argmin(1)]
    pixels[solid, 3] = 255

    return pixels


def crowned(pixels, tops, seed, look=CREAM):
    """Flowstone over its top, column by column; NaN where it has none."""
    cream = paint(skin(pixels.shape[1], seed), look)
    for x in np.flatnonzero(~np.isnan(tops)):
        for row in np.flatnonzero(cream[:, x, 3]):
            at = int(tops[x]) - 16 + row
            if 0 <= at < pixels.shape[0]:
                pixels[at, x] = cream[row, x]

    return pixels


def fringed(pixels, feet, seed, longest=1.0, cream=True):
    """Stalactites under it, column by column, `longest` a share of the kit's; NaN where none hang."""
    width = pixels.shape[1]
    rock, pale = spikes((max(width, 96), 32), seed)
    strip = paint(rock, ROCK)
    if cream:
        front = paint(pale - 0.5, CREAM)
        strip[front[..., 3] > 0] = front[front[..., 3] > 0]
    skip = round(30 * (1 - longest))
    for x in np.flatnonzero(~np.isnan(feet)):
        tail = strip[skip:, x]
        for row in np.flatnonzero(tail[:, 3] > 0):
            at = int(feet[x]) - 2 + row
            if 0 <= at < pixels.shape[0]:
                pixels[at, x] = tail[row]

    return pixels
