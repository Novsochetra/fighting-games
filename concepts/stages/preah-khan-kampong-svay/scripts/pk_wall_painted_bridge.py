"""The parts of the raiders' rope bridge out of wall-scene-c, as `pk_shared_bridge.py` puts them together: the boards of the
scaffold's upper deck, the hoist's post, one at either end, and the rope its stone hangs on. The splinters of the torn
bridge are those of `pk-works`, in the tones of the scene's ropes and without their black line."""
import numpy as np

from pk_sheet import light, solid
from pk_sheet_stones import INK
from pk_wall_painted_cut import WORKS, cut, there_and_back
from pk_wall_painted_wood import post

DECK = (64, 106, 120, 112)
# the rope between the ring and the knot, dark on its left and light on its right
HANGING = (277, 57, 279, 72)
# the scene's rope and its board ends, dark to light, and the light each begins at in the old picture
ROPE = ((58, 37, 27), (104, 66, 41), (145, 92, 49), (188, 122, 62))
FROM_LIGHT = (0, 62, 112, 168)
# rows of the post: its head, a bare length of it, its lashing with a bare row over and under it
HEAD, SHAFT, LASHING = 7, (40, 56), (28, 36)


def boards(length):
    """Edge on, six thick, their top in the light."""
    deck = cut(WORKS, DECK)

    return deck[:, there_and_back(deck.shape[1], length)]


def standing_post(height, lashed):
    """The hoist's post, shorter: its head, then its shaft over and over, and a lashing at each of the rows named."""
    whole = post()
    shaft = whole[SHAFT[0]:SHAFT[1]]
    out = np.concatenate([whole[:HEAD], shaft[there_and_back(len(shaft), height - HEAD)]])
    for row in lashed:
        out[row:row + LASHING[1] - LASHING[0]] = whole[slice(*LASHING)]

    return out


def upright_rope(length):
    return cut(WORKS, HANGING)[there_and_back(HANGING[3] - HANGING[1], length)]


def level_rope(length):
    """The hanging rope laid over to its left, so that its light side is up."""
    return upright_rope(length).transpose(1, 0, 2)[::-1]


def roped(art):
    """A picture of ropes in the scene's four tones; the line round it goes."""
    out = art.copy()
    line = np.abs(out[..., :3] - np.array(INK)).max(-1) < 3
    out[line & solid(out)] = 0
    tones = np.searchsorted(FROM_LIGHT, light(out), 'right') - 1
    out[..., :3] = np.array(ROPE, float)[np.clip(tones, 0, 3)] * solid(out)[..., None]

    return out
