"""The great tree at the screen's left end and its roots, one painting (`chatgpt/rework/il-tree`) in its own
colours: the trunk stands on the paving's end, half out of the picture, its boughs reach in over the lake,
its roots crawl along the paving and hang down over the bridge to their points. The rows over the paving
are the scenery's (`tree_behind`), so fighters walk before them; the rows from its top down lie on the
stone (`roots`). Both come off the one picture, so nothing is joined on that line.
"""
from functools import lru_cache

from np_art import graded, pieces
from np_zone_island_kit import blank, lay, reworked, unplummed

ACROSS, PAVING, WIDE = 146, 136, 384
# where the painting's first column and first row stand on the screen
LEFT, TOP = -30, -4
SHADE = (0.95, 0.99, 0.94)


@lru_cache(maxsize=None)
def tree():
    whole = max(pieces(reworked('il-tree', ACROSS, 48), gap=0), key=lambda one: one.width * one.height)

    return graded(unplummed(whole), SHADE)


def standing(wide, pad):
    """The whole of it on a screen of `wide` columns, `pad` of them before the first."""
    whole = tree()

    return lay(blank(wide), whole, pad + LEFT, TOP + 1 + whole.height)


def tree_behind(wide, pad):
    out = blank(wide)
    out.alpha_composite(standing(wide, pad).crop((0, 0, wide, PAVING)))

    return out


def roots():
    out = blank(WIDE)
    out.alpha_composite(standing(WIDE, 0).crop((0, PAVING, WIDE, out.height)), (0, PAVING))

    return out
