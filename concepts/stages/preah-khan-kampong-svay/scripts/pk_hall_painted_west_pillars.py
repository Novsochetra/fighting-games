"""The pillar of the hall that stands behind the jars, out of `gal-landing-2`, head and foot as painted, its shaft some painted rows
shorter, in the sandstone of the split tower's (`_pillars`). The other one, before the sky, was cut out of `gal-landing` like it,
and then its grain, its joint and its chip were put in by hand (`mended/pillar-hall-east`)."""
import numpy as np

from pk_hall_painted_pillars import SANDSTONE, SANDSTONE_LIGHTS, shorter
from pk_hall_painted_west_find import middle_round
from pk_wall_painted_cut import LUMA, cut, flip, solid

# its painting; from each row on its first and past its last column; past its foot; the rows of its shaft; how high it stands
# here; and how light it is under the roof
SOURCE, PAST, SHAFT, HEIGHT, LIGHT = 'gal-landing-2', 158, (74, 142), 66, 1.12
ENDS = ((59, 288, 311), (66, 289, 310), (67, 290, 309), (71, 291, 308), (72, 292, 306), (144, 291, 308), (147, 290, 309), (151, 288, 311))
# the dark line round it, as the split tower's have it
RIM = SANDSTONE[1]
# the raider stands before its lower half, bare-chested: so the shaft goes down into the shade in small steps, along a slant of one
# row for so many columns; from each of its rows on it has this tone, and its lit side one more, or half a one in the shade
SHADES, SLANT, LIT_SIDE = ((0, 4.5), (0.1, 4), (9, 3.5), (12, 3), (16, 2.5), (22, 2)), 2, 2
# the grain is that of the lighter pillar, column by column: its first column and row there; its pits and its light specks by how
# much darker or lighter they are than what is round them, and how much they move the edge of a shade
GRAIN, ROUND_IT = ('gal-landing', 286, 78), 2
MARKS, UNEVEN = ((0.86, -1), (0.95, -0.5), (1.05, 0), (1.12, 0.5), (np.inf, 1)), 14
# its foot is cut in level lines, and each is whole: the light in the painting, and the tone here. No more than a third of it is
# seen beside the jars, and there three thin mouldings were a comb: the uppermost, these rows of the painting, is left out
ALONG, FOOT_LIGHTS, FOOT_TONES = 2, (34, 50, 62, 80, 105), (0.5, 1, 1.5, 2, 3)
COMB = (144, 147)


def painted():
    """As it is in the painting, with nothing round it and the shorter shaft; the rows of that."""
    top, left = ENDS[0][0], min(start for _row, start, _past in ENDS)
    piece = cut(SOURCE, (left, top, max(end for *_, end in ENDS), PAST))
    rows, columns = np.mgrid[top:PAST, left:left + piece.shape[1]]
    for row, start, end in ENDS:
        piece[rows >= row, 3] = 0
        piece[(rows >= row) & (columns >= start) & (columns < end), 3] = 255
    piece = np.delete(piece, slice(*(row - top for row in COMB)), 0)
    (first, last), too_high = (row - top for row in SHAFT), len(piece) - HEIGHT

    return shorter(piece, first, last, too_high), slice(first, last - too_high)


def in_the_shade(high, wide):
    """The tones of the shaft."""
    source, left, top = GRAIN
    light = cut(source, (left, top, left + wide, top + high))[..., :3] @ LUMA
    grain = light / middle_round(light, np.ones(light.shape, bool), ROUND_IT)
    rows, columns = np.mgrid[:high, :wide]
    down = rows - (wide - 1 - columns) / SLANT + (grain - 1) * UNEVEN
    tones = np.select([down >= row for row, _tone in SHADES[::-1]], [tone for _row, tone in SHADES[::-1]], SHADES[0][1])
    tones[:, :LIT_SIDE] += np.where(rows < SHADES[-1][0], 1, 0.5)[:, :LIT_SIDE]

    return tones + np.select([grain < most for most, _more in MARKS], [more for _most, more in MARKS])


def in_lines(light):
    """The middle light of a few pixels of a row round each."""
    wide = np.pad(light, ((0, 0), (ALONG, ALONG)), mode='edge')

    return np.median(np.lib.stride_tricks.sliding_window_view(wide, 2 * ALONG + 1, 1), -1)


def halves(tones):
    """The sandstone's colours, and those half way between two."""
    ramp, tones = np.array(SANDSTONE, float), np.clip(np.round(tones * 2) / 2, 0, len(SANDSTONE) - 1)

    return (ramp[np.floor(tones).astype(int)] + ramp[np.ceil(tones).astype(int)]) / 2


def pillar():
    piece, shaft = painted()
    own, light = solid(piece), piece[..., :3] @ LUMA * LIGHT
    columns = np.flatnonzero(own[(shaft.start + shaft.stop) // 2])
    tones = np.searchsorted(SANDSTONE_LIGHTS, light).astype(float)
    tones[shaft, columns[0]:columns[-1] + 1] = in_the_shade(shaft.stop - shaft.start, len(columns))
    tones[shaft.stop:] = np.interp(in_lines(light[shaft.stop:]), FOOT_LIGHTS, FOOT_TONES)
    piece[..., :3] = halves(tones) * own[..., None]

    return np.pad(flip(rimmed(np.pad(piece, ((0, 0), (1, 1), (0, 0))))), ((0, 0), (0, 1), (0, 0)))


def rimmed(piece):
    own = solid(piece)
    beside = (np.roll(own, 1, 1) | np.roll(own, -1, 1)) & ~own
    piece[beside] = (*RIM, 255)

    return piece
