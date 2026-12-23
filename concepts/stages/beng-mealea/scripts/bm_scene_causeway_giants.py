"""The two giants astride the last tower of the far shore, each a wide crown in storeys on a pale trunk: the tallest
thing over the moat, so it is drawn by itself, its light on its left like everything else's."""
from functools import cache

import numpy as np
from PIL import Image

from bm_scene_causeway_crowns import BARK, Crown, limb, painted

WIDE, TALL = 128, 92
# where the picture's corner lies on the far shore
AT = (322, 14)
# they stand as far off as the tower does: how much of the morning's air lies before them
AIR, HAZE = np.array([176, 214, 206]), 0.3
# trunk by trunk: where it leaves the boughs, where its roots begin, how thick it is
TRUNKS = (((58, 52), (60, 84), 5), ((86, 66), (85, 90), 4))
# (from, to, how thick, how far it bows), those that go behind the leaves
BOUGHS = (
    ((59, 56), (28, 39), 3, 4), ((60, 53), (44, 28), 3, 3), ((61, 52), (62, 26), 3, -1), ((62, 54), (84, 33), 3, -4),
    ((87, 69), (72, 59), 2, 2), ((87, 68), (88, 52), 2, 0), ((88, 70), (106, 57), 3, -4),
)
# clouds of leaves: (x, y, how far across, how far down, size of a clump, how much sun)
BEHIND = ((62, 32, 28, 8, 5, 0.36), (36, 39, 16, 5, 4.4, 0.34), (90, 38, 14, 6, 4.4, 0.3), (92, 58, 18, 6, 4.4, 0.3))
BEFORE = (
    (56, 21, 22, 7, 5, 0.64), (30, 32, 19, 7, 4.8, 0.64), (82, 28, 19, 7, 4.6, 0.52), (54, 35, 14, 5, 4.2, 0.52),
    (92, 51, 15, 5, 4.2, 0.58), (74, 60, 10, 4, 3.6, 0.52), (104, 59, 12, 5, 3.8, 0.46),
)


def trunk(out, start, end, thick):
    (x0, y0), (x1, y1) = start, end
    for y in range(y0, y1):
        share = (y - y0) / (y1 - y0)
        x = round(x0 + (x1 - x0) * share + np.sin(share * 4) * 0.9)
        # it widens where its roots begin
        wide = thick + round(max(0, share - 0.6) * 9)
        tones = np.linspace(4, 0, wide).round().astype(int)
        x -= (wide - thick) // 2
        out[y, x:x + wide, :3], out[y, x:x + wide, 3] = BARK[tones], 255


def leaves(clouds, seed):
    crown = Crown(WIDE, TALL, seed)
    for x, y, across, down, size, sun in clouds:
        crown.cloud(x, y, across, down, size, sun)

    crown.tufts(0.55, (2, 5))

    return painted(crown)


@cache
def layers():
    """(the leaves behind the wood, the wood, the leaves before it)."""
    wood = np.zeros((TALL, WIDE, 4), np.uint8)
    for start, end, thick, bow in BOUGHS:
        limb(wood, start, end, thick, bow)

    for one in TRUNKS:
        trunk(wood, *one)

    return leaves(BEHIND, 3), wood, leaves(BEFORE, 8)


def giants(pushed=None):
    """Both trees; `pushed` gives how far the wind has a row of the leaves before and behind."""
    behind, wood, before = layers()
    out = np.zeros((TALL, WIDE + 4, 4), np.uint8)
    for picture, late in ((behind, 0.8), (wood, None), (before, 0)):
        for y in range(TALL):
            by = 2 + (pushed(y, late) if pushed and late is not None else 0)
            seen = picture[y, :, 3] > 0
            out[y, by:by + WIDE][seen] = picture[y][seen]

    out[..., :3] = np.where(out[..., 3:] > 0, out[..., :3] * (1 - HAZE) + AIR * HAZE, 0)

    return Image.fromarray(out)
