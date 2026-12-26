"""The plank ways of Baray's Edge: the bridge through the sluice (`rework/edge-walks`), and out of one painting
(`rework/ed-walk`) the old stilt walk that broke in its middle, the jetty under it and the boards that fell."""
from functools import lru_cache, partial

import numpy as np
from PIL import Image

import np_zone_edge_stone as stones
from np_art import graded, painting, pieces
from np_settle import settled
from np_zone_edge_kit import blank

BROWN = dict(multiply=(0.86, 0.84, 0.74), saturation=1.0)


# its wood was painted rosy: the lake's sun has bleached it grey
BLEACHED = dict(multiply=(0.84, 0.88, 0.82), saturation=0.56)
# the jetty's stand in the wet: darker and cooler, so whoever fights before them is seen
DAMP = dict(multiply=(0.78, 0.83, 0.84), saturation=0.9)


# the bridge's boards and beams without the legs, net and stones it has in the painting: its splintered
# end, a stretch from one gap between boards to another, its splintered end again, as columns
SPLINTERS, STRETCH, HEAD = (143, 154), (1, 85), (122, 154)
BEAMS = 12


def bridge():
    """It lies on the leaf's ledge and is lashed to the second pillar, so it needs no leg of its own."""
    painted = pieces(stones.cut('edge-walks', 192, 32), smallest=300)
    whole = max(painted, key=lambda one: one.width).crop((0, 0, 154, BEAMS))
    ends = [whole.crop((left, 0, right, BEAMS)) for left, right in (SPLINTERS, STRETCH, HEAD)]
    ends[0] = ends[0].transpose(Image.FLIP_LEFT_RIGHT)
    out = blank(sum(end.width for end in ends), BEAMS)
    left = 0
    for end in ends:
        out.alpha_composite(end, (left, 0))
        left += end.width

    return graded(out, **BROWN)


@lru_cache(maxsize=None)
def broken():
    """The jetty, the walk over it and the fallen boards, from left to right."""
    painted = pieces(painting(str(stones.REWORK / 'ed-walk.png'), width=192, colours=40), smallest=60)

    return [settled(graded(one, **BLEACHED), 0.03) for one in painted]


# the walk's first row of planks, the middle of its gap, and the landing's steps under it: (from, to, the floor's row)
DECK, GAP, STEPS = 19, 92, [(0, 14, 35), (14, 30, 43), (30, 46, 51), (46, 63, 59)]
# its last two posts are let down to the jetty by so many rows, out of the plain wood over this one; the second leans
SHORT, PLAIN, LEANS = 5, 48, 118


def longer(pixels):
    out = np.zeros((pixels.shape[0] + SHORT, *pixels.shape[1:]), np.uint8)
    out[:PLAIN + SHORT] = pixels[:PLAIN + SHORT]
    out[PLAIN + SHORT:, :LEANS] = pixels[PLAIN:, :LEANS]
    out[PLAIN + SHORT:, LEANS - 1:-1] = pixels[PLAIN:, LEANS:]

    return out


def length(start, end, canvas, left):
    """One of the walk's two lengths, half of the rope over the gap with it, in a picture so wide that its middle
    is the middle of what is walked."""
    pixels = longer(np.asarray(broken()[1]))
    for first, last, row in STEPS:
        pixels[row:, first:last] = 0

    out = blank(canvas, pixels.shape[0])
    out.alpha_composite(Image.fromarray(pixels[:, start:end]), (left, 0))

    return out


def jetty():
    """Down to the screen's last row; its feet are under the water."""
    whole = graded(broken()[0], **DAMP)
    foot = whole.crop((0, whole.height - 4, whole.width, whole.height))
    out = blank(whole.width, whole.height + 2)
    out.alpha_composite(foot, (0, whole.height - 2))
    out.alpha_composite(whole.crop((0, 0, whole.width, whole.height - 2)))

    return out


PICTURES = {
    'decks/npEdgeBridge112': bridge,
    'decks/npEdgeWalk80': partial(length, 0, GAP, 104, 12),
    'decks/npEdgeWalk56': partial(length, GAP, None, 60, 0),
    'dress/ed-jetty': jetty,
    'dress/ed-boards': lambda: broken()[2],
}
