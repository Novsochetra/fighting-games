"""What is left of a pot that is broken, out of the three ChatGPT painted on the court's sheet (`gal-court-parts`): the neck of
a slim jar, and the feet of a jar with wide shoulders and of a low pot, their walls broken and dark inside. Three shards lie by
each.

    ~/flux3-env/bin/python pk_wall_painted_shards.py <picture>    # all of them off the magenta, to be mended in Pixelize
"""
import sys

import numpy as np

from pk_hall_painted_roof_stones import in_halves
from pk_sheet import picture_of
from pk_wall_painted_cut import LUMA, flip, keyed, lay_on, mended, painting, solid
from pk_wall_painted_stones import grown, moved
from pk_wall_painted_tones import calmed

SHEET, MENDED = 'gal-court-parts', 'broken-pots'
# where the three stand on the sheet with their shards, and the first and past the last column of each
ROW, FEET, HIGH = (7, 183, 197, 197), ((8, 28), (78, 98), (148, 168)), slice(184, 196)
# on the row off the magenta: each foot, and its shards from the largest to the smallest
PARTS = {
    'slim': (1, 1, 20, 13), 'slim-a': (24, 2, 30, 9), 'slim-b': (33, 4, 38, 10), 'slim-c': (43, 7, 47, 12),
    'wide': (71, 1, 91, 13), 'wide-a': (94, 2, 100, 9), 'wide-b': (103, 4, 109, 9), 'wide-c': (113, 7, 117, 12),
    'low': (141, 1, 161, 13), 'low-a': (164, 2, 170, 9), 'low-b': (174, 4, 178, 9), 'low-c': (182, 7, 188, 11),
}
# the magenta shines through the dark inside of a pot, which is plum on the sheet: so little green, so much blue to its red
PLUM, PLUM_BLUE, BLUE = 26, 0.3, 54
# the browns it takes, dark to light, where each begins, and what is darker than any clay
INSIDE, INSIDE_LIGHTS, DARKEST = ((38, 24, 18), (50, 31, 22), (62, 38, 26)), (36, 45), 66
# the broken edge where the last light catches it: the hue it is painted in, as light as the evening lets it be
EDGE = (178, 118, 72)
# the sheet is lit as at noon: what share of its light each keeps. A small thing needs more, or it is lost on the stones
DIMMED, DIMMED_SHARD = {'slim': 0.68, 'wide': 0.74, 'low': 0.72}, 0.8
CELL, MIDDLE, APART = (48, 30), 24, 1


def off_the_magenta():
    art = painting(SHEET).copy()
    red, green, blue = (art[..., channel] for channel in range(3))
    in_a_pot = np.zeros(red.shape, bool)
    for first, past in FEET:
        in_a_pot[HIGH, first:past] = True
    plum = in_a_pot & (green < PLUM) & (blue < BLUE) & (blue > PLUM_BLUE * red)
    art[plum] = np.array(INSIDE, float)[np.searchsorted(INSIDE_LIGHTS, art @ LUMA)][plum]

    return keyed(art, ROW)


def part(name):
    """`-` before a name: turned over."""
    x0, y0, x1, y1 = PARTS[name.lstrip('-')]
    piece = mended(MENDED)[y0:y1, x0:x1]
    there = solid(piece)
    rows, columns = np.flatnonzero(there.any(1)), np.flatnonzero(there.any(0))
    piece = piece[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]

    return flip(piece) if name.startswith('-') else piece


def clay_of(whole):
    """The whole pot's own tones and a half between each two, dark to light, and over them the broken edge."""
    tones = np.unique(whole[solid(whole)][:, :3], axis=0)

    return np.vstack([in_halves(tones[np.argsort(tones @ LUMA)]), EDGE])


def like_the_whole(piece, whole, dimmed):
    """Each painted pixel in the tone of the whole pot's clay that is nearest to its light, without speckle but at its edges."""
    clay = clay_of(whole)
    lights = clay @ LUMA
    is_clay = piece[..., 0] > DARKEST
    face = is_clay & ~grown(~is_clay, 1)
    tone = np.searchsorted((lights[1:] + lights[:-1]) / 2, piece[..., :3] @ LUMA * dimmed)
    out = piece.copy()
    out[is_clay, :3] = clay[np.where(face, calmed(tone, is_clay, rounds=1, least=1), tone)][is_clay]

    return out


def darkest(piece):
    return min(piece[solid(piece)], key=lambda own: own[:3] @ LUMA)


def edged(piece, colour, rows, right=False):
    """A line over it and left of it, down to a row, and right of it too."""
    out, there = piece.copy(), solid(piece)
    beside = moved(there, (-1, 0)) | moved(there, (0, -1)) | (moved(there, (0, 1)) if right else False)
    beside[rows:] = False
    out[beside & ~there] = colour

    return out


def broken(whole, foot, before, after, in_the_hall=False):
    """The cell of a broken pot: its foot in the middle, its shards beside it."""
    stands = like_the_whole(part(foot), whole, DIMMED[foot.lstrip('-')])
    left = MIDDLE - stands.shape[1] // 2
    right = left + stands.shape[1]
    on = lay_on(np.zeros((CELL[1], CELL[0], 4)), stands, left, CELL[1] - len(stands))
    if in_the_hall:
        on = edged(on, darkest(whole), CELL[1] - 1, right=True)

    for name in before:
        shard = like_the_whole(part(name), whole, DIMMED_SHARD)
        left -= APART + shard.shape[1]
        lay_on(on, shard, left, CELL[1] - len(shard))
    for name in after:
        shard = like_the_whole(part(name), whole, DIMMED_SHARD)
        lay_on(on, shard, right + APART, CELL[1] - len(shard))
        right += APART + shard.shape[1]

    return on


if __name__ == '__main__':
    picture_of(off_the_magenta()).save(sys.argv[1])
