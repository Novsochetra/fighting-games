"""The hurdle a Thorn Bearer leaves standing where he falls: the very one of his sheet, pixel for pixel, so nothing
changes as he lets go of it; then snapped by a blow, then broken down.

    <python> bm_raider_left_hurdle.py [--look <file>]

writes assets/sprites/lake/bm-hurdle.png, three frames at the raiders' two pixels a world pixel (`density: 2`).
"""
import sys

import numpy as np
from PIL import Image

from bm_raider_hurdle import CANES, PIVOT, STARTS, Lie, canes, hurdle, lashed
from bm_raider_inks import CLEAR, INKS, OUTLINE
from bm_raider_layers import rim_of
from bm_raider_thorns import stamped, thorn
from bm_save import GAME

INK = INKS['thornman']
# a frame, and where the foot of his side of the hurdle is in it
SIZE, FOOT = (72, 76), (20, 73)
# how much is left of each cane, from his side on
LEFT_OF = dict(snapped=(55, 58, 38, 30, 21, 16), down=(17, 21, 9, 14, 6, 10))
# the canes snapped off: where each lies from its broken end, `(x, y, degrees, how long)`, the last one on top
OFF = dict(
    snapped=((13, 31, -38, 26), (17, 23, -52, 22), (10, 40, -24, 22)),
    down=((-14, 1, 4, 24), (14, 1, 0, 32), (11, 7, -10, 30), (12, 10, 14, 24)),
)
# the thorns still on them, as `(x, y, first angle, last angle, how long)`
THORNS = dict(
    snapped=((19, 4, 8, 36, 11), (19, 11, 8, 36, 8), (30, 20, 30, 62, 9), (25, 27, 34, 66, 10), (28, 6, 14, 44, 8), (1, 53, 78, 34, 8), (6, 57, 82, 40, 9)),
    down=((-9, 4, 96, 62, 9), (1, 18, 80, 44, 8), (22, 7, 80, 44, 9), (30, 4, 74, 40, 10), (38, 3, 60, 30, 9), (31, 16, 88, 52, 8)),
)
# rope ends hanging from what they held, a pixel at a time down
ENDS = dict(snapped=((8, 41, 6), (9, 39, 6)), down=((8, 9, 6),))


def off_cane(grid, x, y, degrees, long):
    """One cane by itself, four pixels thick, light on top, a joint half way along it, its broken end frayed."""
    lie = Lie(0)
    turn = np.radians(degrees)
    along = (lie.x - x) * np.cos(turn) + (lie.y - y) * np.sin(turn)
    over = np.round((lie.y - y) * np.cos(turn) - (lie.x - x) * np.sin(turn))
    here = (along >= np.where(over % 2 == 0, 0, 2)) & (along <= long) & (over >= -1) & (over <= 2)
    tone = np.select([over > 1, over > 0, over > -1], [INK.at['cane'], INK.at['cane_mid'], INK.at['cane_mid']], INK.at['cane_shade'])
    tone = np.where(np.abs(along - long * 0.55) < 0.7, INK.at['cane_dark'], tone)
    layer = np.where(here, tone, CLEAR)
    grid[rim_of(here) & (grid != CLEAR)] = INK.at['line']
    grid[here] = layer[here]


def broken(state):
    """What a blow leaves standing, the canes it broke hanging or lying over it."""
    lie = Lie(0)
    laid = [(wide, high, first) for (wide, _, first), high in zip(CANES, LEFT_OF[state])]
    grid, held = canes(INK, lie, laid), lie.x < STARTS[2]
    if state == 'snapped':
        grid = np.where(held, lashed(grid, INK, lie), lashed(grid, INK, lie, (10,)))
    else:
        grid = np.where(held, lashed(grid, INK, lie, (10,)), grid)

    for piece in OFF[state]:
        off_cane(grid, *piece)

    for x, y, first, last, long in THORNS[state]:
        stamped(grid, INK, (PIVOT + x, PIVOT - 1 - y), thorn(first, last, long))

    for x, y, long in ENDS[state]:
        for down in range(long):
            grid[PIVOT - 1 - y + down, PIVOT + x + down % 2] = INK.at['skin' if down % 3 else 'brown']

    return grid


def framed(grid):
    """The grid's middle on the frame, his one dark outline round it."""
    wide, high = SIZE
    top, left = PIVOT - 1 - FOOT[1], PIVOT - FOOT[0]
    cut = grid[top : top + high, left : left + wide]
    if (cut != CLEAR).sum() != (grid != CLEAR).sum():
        raise ValueError('the hurdle does not fit its frame')

    solid = cut != CLEAR
    out = np.zeros((high, wide, 4), np.uint8)
    out[solid] = np.column_stack([INK.colours[cut[solid]], np.full(solid.sum(), 255)])
    out[rim_of(solid)] = (*OUTLINE, 255)

    return Image.fromarray(out)


def main():
    pictures = [framed(grid) for grid in (hurdle(INK, 0), broken('snapped'), broken('down'))]
    row = Image.new('RGBA', (SIZE[0] * len(pictures), SIZE[1]))
    for place, picture in enumerate(pictures):
        row.paste(picture, (place * SIZE[0], 0))

    path = sys.argv[sys.argv.index('--look') + 1] if '--look' in sys.argv else GAME / 'sprites/lake/bm-hurdle.png'
    row.save(path, optimize=True)
    print(path, row.size)


if __name__ == '__main__':
    main()
