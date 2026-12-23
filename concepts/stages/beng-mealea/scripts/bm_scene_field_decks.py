"""The raiders' decks in the Rubble Field: the boardwalk over the fallen stones, the high deck over the
court and the shelf slung from the great tree's bough."""
import numpy as np

from bm_props_bits import beam
from bm_props_decks import plank_ends, spliced_post
from bm_props_matter import blank, cropped, lay, outlined, painted, put
from bm_props_parts import knot as tied
from bm_props_parts import mossed, shaded
from bm_props_parts import roped as roped_on
from bm_props_shapes import stone
from bm_props_wood import board, upright
from bm_scene_field_hangs import loop, rope_end, vine
from bm_scene_field_lookout import lookout
from bm_scene_field_rope import cord, knot, loose, roped, turns
from bm_scene_field_span import BEFORE, baulk
from bm_sets_cut import columns, cut, in_zone, matter

NEW = 'new_timber'


def drums(out, x, top, tall):
    """Pieces of a temple column the raiders found lying about, put up as a post."""
    y, number = top, 0
    while y < top + tall:
        high = min((15, 11, 17, 13, 16)[number % 5], top + tall - y)
        put(out, stone(13, high + 1, x + number * 7, base=0.54 - 0.03 * number), 'odd_stone' if number == 1 else 'stone', x - 2 + (number % 2), y)
        y, number = y + high, number + 1

    return out


def braced(out, one, other, top, foot):
    """A cross of thin boards in the bay between two posts, one of them behind the other."""
    beam(out, (one, foot), (other, top), 4, NEW, one, base=0.3)
    beam(out, (one, top), (other, foot), 4, NEW, other, base=0.36)

    return out


def walk(width, posts, seed, crossed=(), stones=(), spliced=(), strutted=None):
    """A deck of board ends on posts, each (x, how far under the deck its foot is); `strutted` are those with a short brace
    to their right, all that have room for one if none are named."""
    out = blank(width, max(tall for _, tall in posts) + 1)
    for one, other in crossed:
        braced(out, posts[one][0] + 5, posts[other][0] + 3, 15, min(posts[one][1], posts[other][1]) - 8)

    for i, (x, tall) in enumerate(posts):
        if i in stones:
            drums(out, x, 13, tall - 13)
            continue

        if (i, i + 1) not in crossed and x + 24 < width and (strutted is None or i in strutted):
            beam(out, (x + 4, 30), (x + 22, 11), 4.4, NEW, 7 + i, base=0.4)

        put(out, upright(board, 8, tall - 6, seed + i, base=0.55 - 0.04 * (i % 2)), NEW, x, 7)
        put(out, stone(12, 6, seed + 10 + i, base=0.52, wear=1), 'stone', x - 2, tall - 5)
        if i in spliced:
            spliced_post(out, x, tall - 32)

    put(out, board(width - 2, 7, seed, base=0.52), NEW, 1, 6)
    shaded(out, (2, 13, width - 2, 17), 0.24)
    plank_ends(out, width, seed + 1, low=8)
    for i, (x, _) in enumerate(posts):
        if i not in stones:
            tied(out, x + 1, 8)

    return outlined(mossed(out, seed, 0.4, 2), but=('rope',))


def loading_stage():
    """Four blocks of boards a step over the rest, where the planks are piled: braced, as it carries most."""
    out = walk(64, ((4, 64), (50, 72)), 61, crossed=((0, 1),))
    vine(out, 34, 14, 21, 5)
    rope_end(out, 40, 13, 24)

    return painted(out, 'field')


def boards():
    """The boardwalk, seven blocks long, its feet down on a floor that falls away under it."""
    out = walk(112, ((4, 64), (40, 56), (74, 64), (99, 64)), 41, stones=(1,), spliced=(2,))
    loop(out, 16, 13, 20, 9)
    vine(out, 60, 14, 28, 11)
    vine(out, 65, 14, 15, 12)
    rope_end(out, 90, 13, 17)
    lashed(out, 99, 24)

    return painted(out, 'field')


def lashed(out, x, y):
    """The baulk the old span's strut stands on, tied across the last post: a turn of rope on each side, and the cross
    over the middle."""
    lay(out, cropped(baulk(), (0, 0, BEFORE, 11)), out.width - BEFORE, y)
    for side in (x - 2, x + 8):
        roped_on(out, side, y + 1, y + 10)

    tied(out, x + 1, y + 3)

    return out


def high_deck():
    """The deck over the court: one short brace in its first bay, and nothing hangs where they fight under it."""
    out = walk(160, ((4, 64), (54, 64), (98, 64), (146, 64)), 53, spliced=(2,), strutted=(0,))
    vine(out, 139, 14, 11, 23)

    return painted(out, 'field')


SHELF, UP = 48, 46
# where each rope goes over the bough, in the picture: (its left side, the bark's first row there, its last)
SLUNG = ((4, 21, 34), (38, 8, 18))


def slung(tones, x, top, foot):
    """A rope thrown over the bough and made fast: up from the shelf to a knot under the bark, turned round that, an
    end left over."""
    cord(tones, [(x + 1, UP + 1), (x + 2, foot + 3)])
    turns(tones, x - 3, top, foot + 1)
    knot(tones, x, foot)

    return loose(tones, x + 5, foot + 3, 8)


def shelf():
    """A plank on two ropes thrown over the great tree's bough."""
    plank = matter(cut('field-timber', (23, 96, 70, 103)), 'new_timber rope')
    out = blank(SHELF, UP + 9)
    lay(out, columns(plank, ((0, 20), (19, 47))), 0, UP)
    image = in_zone(out, 'field')
    tones = np.full((UP + 9, SHELF), np.nan)
    for place in SLUNG:
        slung(tones, *place)

    ropes = roped(tones)
    # under the plank each comes round to its own knot
    ropes.alpha_composite(image)
    under = np.full((UP + 9, SHELF), np.nan)
    for x, *_ in SLUNG:
        cord(under, [(x + 1, UP - 1), (x + 1, UP + 6)])
        knot(under, x - 1, UP + 4)

    ropes.alpha_composite(roped(under))

    return ropes


DECKS = {
    'field-boards-64': loading_stage, 'field-boards-112': boards, 'field-high-160': high_deck, 'field-shelf-48': shelf, 'field-lookout-48': lookout,
}
