"""What the fall's own diggings are made of (sp_ride_fall_cuts.py): a way hacked into the earth, no side of it straight,
its rim the wall's own stones; boards with snapped ends; and the figs' limbs that have grown through and over them.
"""
import numpy as np

import sp_ride_hollow as inside
from sp_zone_dig_draw import SHADE
from sp_zone_fig_draw import root

# a sawn board from its lit side to the far one
BOARD = [(176, 142, 106), (140, 106, 78), (126, 94, 72), (138, 104, 76), (106, 82, 66), (84, 68, 60)]
RAW, SEAM = (196, 164, 116), (40, 40, 44)
# a living limb of the great root beside it, as pale as that is
LIMB = [(186, 188, 160), (146, 152, 126), (108, 118, 98), (74, 92, 88), (44, 60, 64)]
STONE = [(136, 128, 108), (104, 102, 90), (72, 80, 80)]


def steps(size, rng, tall, deep, corner=0):
    """how far in a side stands, stone by stone; farther in at its two ends"""
    out = []
    while len(out) < size:
        out += [int(rng.integers(0, deep + 1))] * int(rng.integers(*tall))

    ends = np.minimum(np.arange(size), np.arange(size)[::-1]) // 3

    return np.array(out[:size]) + np.maximum(0, corner - ends * 2)


def dug(width, height, kind, seed):
    """the hollow, its floor's row, and which of it is open: outside that the wall is whole"""
    rng = np.random.default_rng(seed)
    values = inside.back_wall(width, height, kind, seed)
    values[..., 3] = 255
    floor = inside.sill(values, rng)
    left, right = steps(height, rng, (5, 10), 6, 7), steps(height, rng, (5, 10), 6, 7)
    top, foot = steps(width, rng, (6, 14), 4, 3), steps(width, rng, (6, 14), 3)
    ys, xs = np.mgrid[:height, :width]
    way = (xs >= left[:, None]) & (xs < width - right[:, None]) & (ys >= top[None]) & (ys < height - foot[None])
    values[..., 3] = way * 255.0

    # the wall it was cut through: its end lit down the left, its shade under the top and before the right
    for y in range(floor):
        thick = 3 + (y // 6 * 7) % 3
        row = slice(left[y], left[y] + thick)
        values[y, row, :3] = STONE[0] if y % 7 == 0 else STONE[1]
        values[y, left[y] + thick - 1, :3] = STONE[2]
        values[y, left[y] + thick:left[y] + thick + 2, :3] *= 0.6

    for down, light in ((0, 0.3), (1, 0.45), (2, 0.62), (3, 0.8)):
        shaded = way & (ys == top[None] + down)
        values[shaded, :3] = values[shaded, :3] * light + SHADE * (1 - light) * 0.6

    values[(xs >= width - right[:, None] - 2) & way, :3] *= 0.55

    return values, floor, way


def board(long, wide, rng, snapped=(0, 0)):
    """a board standing up, `snapped` how deep its top and its foot are splintered"""
    tones = np.array([BOARD[min(5, round(i * 5 / max(1, wide - 1)))] for i in range(wide)], float)
    values = np.dstack([np.tile(tones, (long, 1, 1)), np.full((long, wide), 255.0)])
    for _ in range(wide // 2 + 1):
        x, y = int(rng.integers(1, wide - 1)), int(rng.integers(0, long - 6))
        values[y:y + int(rng.integers(6, 22)), x, :3] = BOARD[4]

    if long > 24:
        y = int(rng.integers(8, long - 8))
        values[y:y + 2, wide // 2:wide // 2 + 2, :3] = SEAM

    for end, deep in enumerate(snapped):
        for x in range(wide if deep else 0):
            lost = int(rng.integers(0, deep + 1))
            rows = slice(0, lost) if end == 0 else slice(long - lost, long)
            values[rows, x] = 0
            tip = lost if end == 0 else long - lost - 1
            values[tip, x, :3] = RAW

    return values


def over(values, layer, keeps=0.55):
    """`layer` over it all, its shade on what is open or stands to its lower right"""
    solid = layer[..., 3] > 0
    shade = np.zeros_like(solid)
    for by in (1, 2):
        shade[by:, by:] |= solid[:-by, :-by]

    shade &= ~solid & (values[..., 3] > 0)
    values[shade, :3] = values[shade, :3] * keeps
    values[solid] = layer[solid]


def laid(values, piece, x, y, lean=0.0, across=False):
    """`piece` at its top left, each row (or, `across`, each column) `lean` farther aside"""
    layer = np.zeros_like(values)
    for i, j in zip(*np.nonzero(piece[..., 3])):
        row, column = (y + i + round(lean * j), x + j) if across else (y + i, x + j + round(lean * i))
        if 0 <= row < values.shape[0] and 0 <= column < values.shape[1]:
            layer[row, column] = piece[i, j]

    over(values, layer)


def limb(values, points, rng, tones=LIMB):
    """a living root over all of it; `points` are (across, down, radius)"""
    drawn = np.zeros(values.shape, np.uint8)
    root(drawn, points, rng, tones)
    over(values, drawn.astype(float))
