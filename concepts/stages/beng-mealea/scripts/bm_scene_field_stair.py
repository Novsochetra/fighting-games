"""What the raiders' ramp and their stage at the road's end are both built of: treads of board ends over a crossboard,
squared posts on flat stones, and girts tied from post to post."""
from bm_props_bits import beam
from bm_props_decks import plank_ends
from bm_props_matter import blank, lay, put
from bm_props_parts import girt, shaded
from bm_props_shapes import stone
from bm_props_wood import board, upright

NEW = 'new_timber'


def treads(out, levels, at, seed=40):
    """`levels`: each tread as (from, to, the row a foot stands on), in the columns and rows `at` is counted in. A lit
    line runs along the top of each; the board under it lies two steps darker."""
    for i, (start, end, row) in enumerate(levels):
        left, right, top = start - at[0], end - at[0], row - at[1]
        put(out, board(right - left + 2, 7, seed + 20 + i, base=0.36), NEW, left - 1, top + 5)
        shaded(out, (left, top + 11, right + 1, top + 15), 0.26)
        # a board's end stands out a little over the step under it
        ends = plank_ends(blank(right - left + 3, 7), right - left + 3, seed + i, wides=(6, 11))
        ends.light[1, 1:-1] = 0.96
        lay(out, ends, left - 2, top)

    return out


def post(out, x, top, foot, seed, base=0.56, wide=9, pad=True):
    """A squared post from the row `top` down to `foot`, where it stands on a flat stone."""
    put(out, upright(board, wide, foot - top, seed, base=base), NEW, x, top)
    if pad:
        put(out, stone(wide + 5, 7, seed + 10, base=0.5, wear=1), 'stone', x - 2, foot - 3)

    return out


def girted(out, y, left, right, posts, seed):
    """A board along the posts it is tied to, two turns of rope at each."""
    put(out, board(right - left, 6, seed, base=0.44), NEW, left, y)
    for x in posts:
        girt(out, y, x - 1, x + 10, thick=2)
        girt(out, y + 4, x - 1, x + 10, thick=2)

    return out


def strut(out, start, end, seed, base=0.4, thick=4.6):
    return beam(out, start, end, thick, NEW, seed, base=base)
