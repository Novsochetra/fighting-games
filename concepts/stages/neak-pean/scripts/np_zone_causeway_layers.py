"""The lake behind the Drowned Causeway's road: `cw-mid`, `cw-near` and `cw-front`. The landing has its
drowned trees, the quay a broken gallery, the pillars and the boardwalk open water with the old causeway
going off to the island over it (`cw-mid`), and the wooded shore comes in only as the road ends.

A layer's column is on the screen at `column - (k + 534) * parallax`; the camera rests at k = 59, 427, 769.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_layers.py"""
import sys

from np_art import pieces, save, trimmed
from np_fit import folded
from np_jade_ink import inked
from np_layers_water_kit import aired, blank
from np_settle import settled
from np_zone_causeway_air import AIR, glints, strokes, wet_foot
from np_zone_causeway_far import avenue, front, gallery, shore, streaks
from np_zone_causeway_painted import tinted
from np_zone_edge_kit import drawn

# which of the painting's dead trees, from its left
NEST_TREE, LEANING_TREE, FORKED_TREE = 1, 3, 4
# the stork painted on the nest, down to the nest's rim: a living one stands there (np_zone_causeway_stork.py)
OLD_STORK = (12, 0, 35, 17)
# drowned wood, bleached: its violet shade gone to the lake's grey
BLEACHED = dict(multiply=(0.94, 0.94, 0.86), saturation=0.66)
# the row the lake's own things stand on: a hand behind the road, over whose edge their image lies
FOOT = 174


def wood(kind, share):
    """A painted tree with the grass at its foot, wet where it stands in the lake."""
    painted = pieces(drawn('dead-trees'), gap=0, smallest=200)[kind]

    return aired(wet_foot(trimmed(tinted(painted, **BLEACHED))), AIR, share, 24)


def empty_nest():
    tree = wood(NEST_TREE, 0.12)
    tree.paste((0, 0, 0, 0), OLD_STORK)

    return tree


def standing(width, things, seed, colours=40):
    """(piece, its left column, its waterline, how much of the lake its image takes): every image first,
    then every thing, farthest first. `None` casts no image."""
    canvas = blank(width)
    ordered = sorted(things, key=lambda thing: thing[2])
    for piece, x, line, share in ordered:
        if share is not None:
            strokes(canvas, piece, x, line, share, min(piece.height, 44), seed)

    for piece, x, line, _ in ordered:
        canvas.alpha_composite(piece, (max(x, 0), line - piece.height), (max(-x, 0), 0))
        glints(canvas, x - 4, x + piece.width + 4, line, seed + x)

    return folded(canvas, colours)


def mid():
    pillars = avenue()
    canvas = standing(877, [(wood(FORKED_TREE, 0.42), 168, 137, 0.45)], 31)
    for piece, x, line in pillars:
        streaks(canvas, piece, x, line)
        canvas.alpha_composite(piece, (x, line - piece.height))

    return folded(canvas, 40)


def plants():
    return settled(inked(front()), 0.02)


def near():
    """Behind the weir the road's own water lies from the row 172 down, so all that is seen past it stands
    at that line or above."""
    return standing(1370, [
        # the landing's two trees, left of where the island hangs
        (wood(LEANING_TREE, 0.12), 214, FOOT, 0.3),
        (empty_nest(), 404, FOOT, 0.3),
        # in the empty water between the quay and the lookout, clear of the raiders' load
        (gallery(), 558, 172, None),
        # the wooded shore, only behind the far bank and past it
        (shore(228, 0.36), 1136, 172, None),
    ], 35, 48)


if __name__ == '__main__':
    wanted = sys.argv[1:]
    for name, paint in {'cw-mid': mid, 'cw-near': near, 'cw-front': plants}.items():
        if not wanted or name in wanted:
            print(save(paint(), f'{name}.png'))
