"""The fishers' things on the dyke, whole out of one painting (`rework/edge-props`): the jars and the stores
raiders hide behind, the windlass, the lamp post, and the post's own lamp once more, to hang in the culvert."""
from functools import partial

import np_zone_edge_stone as stones
from np_art import graded, pieces, trimmed

JARS, TRIPOD, STORES, LAMP, WINDLASS, GONG = range(6)
# the painting's shade leans to rose; the morning turns it brown
BROWN = dict(multiply=(0.9, 0.93, 0.8), saturation=0.8)
# the lamp and its cord in the picture of the post, without the arm
HUNG = (17, 11, 29, 32)


def prop(which):
    return graded(pieces(stones.cut('edge-props', 208, 36), smallest=60)[which], **BROWN)


def stores():
    """Darker and cooler than the rest: raiders come out before it, in brown cloth and brown hats."""
    return graded(prop(STORES), (0.76, 0.81, 0.8), 0.85)


def jars():
    """A step up into the morning: a black hero stands before them at the first fight."""
    return graded(prop(JARS), (1.06, 1.08, 1.06), 0.92, 15)


def lamp():
    return trimmed(prop(LAMP).crop(HUNG))


PICTURES = {
    'dress/ed-hide-jars': jars,
    'dress/ed-hide-stores': stores,
    'dress/ed-winch': partial(prop, WINDLASS),
    'dress/ed-lamp-post': partial(prop, LAMP),
}
