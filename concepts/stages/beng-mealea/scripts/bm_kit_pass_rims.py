"""The gallery's rims, all of its atlas that is ever seen, as the wall behind them is painted for its road:
the two rows of light along a walk line, the four columns of a wall's end that the game keeps the wall
out of, the shade under a lintel, and the thin ledges, which are nothing but a rim."""
import numpy as np

from bm_kit_atlas import CELL, HALF, WALK
from bm_kit_road_stones import NOTCHES, SIDE_ROWS

# the slabs that stand a pixel proud of the rest, from notch to notch, so no walk line is ruled
PROUD = ((18, 31), (45, 55))
# how thick the slab at an open end is, in the wall too
END = 8
# the light of a walk line, bright where the slab is whole: (from the column, row 0, row 1)
LIGHT = ((0, 7, 6), (9, 7, 7), (14, 6, 5.4), (24, 7, 6.4), (31, 7, 6), (39, 6.4, 5.6), (47, 7, 6.6), (58, 6.4, 6))
# across a wall's end from its open edge: the arris in the light, the one in the shade
ARRIS = dict(l=(5.2, 4.2, 3.7, 3.6), r=(0.9, 2.0, 3.0, 3.4))
# a side's two stones as (its first row, how tall), and the rows of each its light is lost on
STONES = ((0, 13), (13, 19))
DULL = (4, 5, 9, 17, 18, 25, 26, 27)
CHIPPED = (0, 12, 13, 14, 31)
SOFFIT = (1.9, 1.3, 0.8, 0.3)
# the thin ledge: a slab's rows, its slabs as (first column, how long, how thick), the stubs under them
LEDGE = (7, 6.2, 4.9, 4.4, 4.2, 3.2)
LEDGE_SLABS = ((0, 22, 5), (22, 15, 6), (37, 27, 5))
LEDGE_STUBS = ((3, 9), (19, 6), (33, 13), (54, 7))


def light(width, ends):
    out = np.full((WALK + CELL, width), np.nan)
    for (first, upper, lower), after in zip(LIGHT, (*(at for at, _, _ in LIGHT[1:]), 64)):
        out[WALK, first:after], out[WALK + 1, first:after] = upper, lower

    if width > CELL:
        for first, after in PROUD:
            out[WALK - 1, first:after] = 6.4

        for x in NOTCHES:
            out[WALK, x], out[WALK + 1, x] = 4.4, 2.2

    if 'l' in ends:
        out[WALK, 0] = np.nan

    if 'r' in ends:
        out[WALK, -1], out[WALK + 1, -1] = np.nan, 3

    return out


def side(which, rows=SIDE_ROWS):
    out = np.full((rows, CELL), np.nan)
    columns = np.arange(4) if which == 'l' else CELL - 1 - np.arange(4)
    for first, tall in STONES:
        out[first:first + tall, columns] = ARRIS[which]
        out[first + tall - 1, columns] = 0.6

    if which == 'l':
        out[list(DULL), 0] = 3.6

    out[list(CHIPPED), columns[0]] = np.nan

    return out


def corner(which):
    """A slab's end over the first stone of the wall it lies on."""
    out = side(which)[:CELL]
    columns = np.arange(4) if which == 'l' else CELL - 1 - np.arange(4)
    out[:END, columns] = np.array(ARRIS[which]) + 0.7
    out[END - 1, columns] -= 1.2
    out[END:END + 2, columns] = 0.5
    out[END:END + 2, columns[0]] = np.nan

    return out


def soffit(width, ends):
    out = np.full((CELL, width), np.nan)
    out[CELL - 4:] = np.array(SOFFIT)[:, None]
    for x in (8, 27, 41, 60) if width > CELL else ():
        out[CELL - 4:, x] = 0.4

    if 'l' in ends:
        out[-1, 0] = np.nan

    if 'r' in ends:
        out[-1, -1] = np.nan

    return out


def ledge(width, ends):
    """A slab half a block thick on stubs of the corbels that held it."""
    out = np.full((CELL, width), np.nan)
    slabs = LEDGE_SLABS if width > CELL else ((0, width, 5),)
    for first, long, thick in slabs:
        rows = np.array(LEDGE)[[*range(thick - 1), 5]]
        out[:thick, first:first + long] = rows[:, None]
        out[1:thick, first + long - 1] = 1.2
        out[2:thick - 1, first] += 0.9
        out[thick, first:first + long] = 0.6

    for first, long in LEDGE_STUBS if width > CELL else ():
        out[HALF - 2:HALF, first:first + long] = np.array((2.4, 1.4))[:, None]

    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            out[:, order][0, 0] = np.nan
            out[:, order][4:, 0] = np.nan
            out[:, order][5:, :3] = np.nan

    return out


def rims(of):
    """Every part the atlas wants, `of` painting the tones of one: `light`, `side`, `corner`, `soffit` or
    `ledge`. The inside corners stay clear: the wall is whole there."""
    clear = np.zeros((CELL, CELL, 4), np.uint8)
    wide = dict(run=(64, ''), left=(CELL, 'l'), right=(CELL, 'r'), one=(CELL, 'lr'))
    sides = {hand: of(side(hand), 'side') for hand in 'lr'}

    return dict(
        tops={key: of(light(*size), 'light') for key, size in wide.items()},
        treads={key: of(ledge(*size), 'ledge') for key, size in wide.items()},
        feet={key: of(soffit(*size), 'soffit') for key, size in wide.items() if key != 'one'},
        round=dict(top=(), foot=()),
        sides=sides,
        corners={**{hand: of(corner(hand), 'corner') for hand in 'lr'}, 'bl': clear, 'br': clear},
        inner=dict.fromkeys(('TL', 'TR', 'BL', 'BR'), clear),
        post=np.concatenate([sides['l'][:CELL, :HALF], sides['r'][:CELL, HALF:]], 1),
    )
