"""The leaves over the pools that belong to the giant: its own two boughs, come out from behind its trunk at the
screen's top, from `spung-tree`. The dark roof nearer than the road is np_zone_pools_roof.py's.
"""
from np_art import MISSION, graded, painting
from np_pools_paint import far_off

SPUNG_TONE = (0.7, 0.72, 0.62)
# the giant's two boughs in their painting, each with some of the trunk it grows from, which goes behind the
# giant's; and the offset its left edge comes to
BOUGHS = [((0, 96, 158, 176), -122), ((222, 104, 384, 176), 22)]


def boughs(out, pad):
    """To be set down before the giant, which hides where they were cut from their own trunk."""
    tree = painting(MISSION / 'chatgpt/spung-tree.png', width=384, colours=32)
    toned = far_off(graded(tree, multiply=SPUNG_TONE, saturation=0.75), 0.1, 32)
    for box, offset in BOUGHS:
        out.alpha_composite(toned.crop(box), (offset + pad, 0))

    return out
