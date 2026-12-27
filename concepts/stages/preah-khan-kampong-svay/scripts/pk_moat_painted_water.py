"""The still water of the Lily Moat before the far bank, in two depths (`moat/water-mid`, `-near`), and the strokes of light that
drift on it under the raft and before it (`lake`, `lake-front`, nothing else in them), from the plain water on the sheet
`moat-parts`. That is the same left and right of its middle, so each few rows of it lie another way along. The last sun on the water
(`moat/sun-path`) is that of `moat-scene`.

    ~/flux3-env/bin/python pk_moat_painted_water.py
"""
from functools import cache

import numpy as np

from pk_moat_painted_keep import BARE, kept, lapped
from pk_moat_painted_scene import SHEET, SHORE, scene, serpent, still, without_specks
from pk_moat_painted_tones import strokes_at, water_at
from pk_wall_painted_cut import LUMA, painting, solid
from pk_wall_painted_stones import parts

# where it lies on the sheet, and the screen's row of its first
LEFT, TOP, WIDE, HIGH, ROW = 8, 134, 368, 80, 135
# the two bands: rows of the screen, and how wide each is
MID, NEAR = ((160, 172), 736), ((172, 216), 1104)
# the strips before and behind the raft: rows of the screen, width
LAKE, FRONT = ((186, 216), 504), ((196, 216), 504)
# a stroke is as light as this much between the still water and its own colour; from here on it is one at all, as it fades out at
# its ends
LIGHTEST, FAINT, SEEN = 0.92, 0.16, 0.26
# so many of all strokes stay, and how strong they are, turn by turn
STAY, STRENGTHS = 0.62, (0.9, 0.55, 0.36, 0.7, 0.45)
COLOURS = 64
# the sun's path: its columns in the painting, those that every stroke of it touches, how much lighter than the still water it is,
# and how large a stroke of it at least
PATH, MIDDLE, SUNLIT, SPECK = (252, 336), (276, 312), 24, 4
# in that part: rows, columns, and the column its strokes come to; each ends so many columns sooner than those, or goes on into the
# path's own middle
BESIDE, ENDS = (9, 55, 44, 62, 5), (4, -7, 1, -3, 5, -10, 2, -5)
# but these, whose ends are to be seen on the screen that the owner has approved, stay as they were there
APPROVED = (10, 15, 22, 36)


@cache
def share():
    """How much of a stroke every pixel of the sheet's water is, from 0 to 1; its blue dashes are still water."""
    art = painting(SHEET)[TOP:TOP + HIGH, LEFT:LEFT + WIDE]
    light = art @ LUMA
    dark = np.percentile(light, 30, axis=1, keepdims=True)
    bright = np.percentile(light, 99.5, axis=1, keepdims=True)

    return np.clip((light - dark) / np.maximum(bright - dark, 40), 0, 1) * (art[..., 0] > art[..., 2] + 14)


@cache
def strokes():
    """Every stroke with a strength of its own, and some of them gone."""
    part = share()
    found = parts(part > FAINT)
    out = np.zeros_like(part)
    for number in range(1, found.max() + 1):
        chance = np.random.default_rng(number * 7 + 3).random()
        if chance < STAY:
            own = found == number
            out[own] = part[own] * STRENGTHS[number % len(STRENGTHS)] * LIGHTEST

    return out


def groups():
    """The rows between which no stroke is cut."""
    open_rows = ~((strokes()[1:] > 0) & (strokes()[:-1] > 0)).any(1)
    ends = [0, *(np.flatnonzero(open_rows) + 1), HIGH]

    return list(zip(ends[:-1], ends[1:]))


def laid(rows, wide, seed=0):
    """The strokes on these rows of the screen, as wide as asked for: every group of rows moved along by a way of its own."""
    out = np.zeros((HIGH, wide))
    for number, (first, past) in enumerate(groups()):
        way = int(np.random.default_rng(number * 31 + seed).integers(0, WIDE))
        part = strokes()[first:past]
        if (number * 5 + seed) % 3 == 0:
            part = part[:, ::-1]
        out[first:past] = part[:, (np.arange(wide) + way) % WIDE]

    return out[rows[0] - ROW:rows[1] - ROW if rows[1] - ROW <= HIGH else HIGH]


def at_rows(rows, wide, seed=0):
    """The same down to the screen's foot: the sheet ends a row before it."""
    part = laid(rows, wide, seed)
    missing = rows[1] - rows[0] - len(part)

    return np.concatenate([part, np.zeros((missing, wide))]) if missing else part


def band(rows, wide, seed):
    lit = at_rows(rows, wide, seed)[..., None]
    still, stroke = (tones(np.arange(*rows))[:, None] for tones in (water_at, strokes_at))

    return np.dstack([still + (stroke - still) * lit, np.full(lit.shape[:2], 255.0)])


def strip(rows, wide, seed, least):
    """Only the strokes, and only those that are light enough."""
    lit = at_rows(rows, wide, seed)
    whole = band(rows, wide, seed)
    whole[..., 3] = (lit > least) * 255.0

    return whole * (lit > least)[..., None]


def path(ends=ENDS):
    first, past = PATH
    art = scene()[SHORE + 1:, first:past]
    lit = (art - still()[1:, None]) @ LUMA > SUNLIT
    lit = without_specks(lit & ~serpent()[SHORE + 1:, first:past], SPECK)
    found = parts(lit)
    lit &= np.isin(found, found[:, MIDDLE[0] - first:MIDDLE[1] - first])

    out = np.dstack([art, lit * 255.0]) * lit[..., None]
    beside(out, ends)

    return out


def beside(out, ends):
    """Strokes of its own right side, turned over, lie left of what stands in the water before its middle."""
    top, below, left, right, at = BESIDE
    painted = out.copy()
    for number, row in enumerate(row for row in range(top, below) if row % 5 < 3):
        sooner = 0 if row in APPROVED else ends[number % len(ends)]
        side = painted[row, left + sooner:right][::-1]
        place = out[row, at:at + len(side)]
        empty = ~solid(place) & solid(side)
        place[empty] = side[empty]


if __name__ == '__main__':
    kept('water-mid', lapped(band(*MID, 1)), COLOURS, like=band(*MID, 1))
    kept('water-near', band(*NEAR, 2), COLOURS)
    kept('sun-path', path(), COLOURS, like=path((0,)))
    kept('lake', strip(*LAKE, 5, SEEN), 24, BARE)
    kept('lake-front', strip(*FRONT, 9, SEEN), 24, BARE)
