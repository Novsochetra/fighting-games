"""Where the old well stands on the Conduit's roof. The roof's own uppermost courses, mossy and broken, stand before
the wall's foot (`roofed`), and only the well's carved lintel hangs down past the screen's top, over the round
chamber (`ride/np-well-lap`): one whole old stone, so nothing of the wall ends on a line of its own."""
import numpy as np
from PIL import Image

from np_rides_paint import GREY, cheapest_way
from np_zone_conduit_stone import crown

# the roof's courses over the Conduit's top, the wall's first column in them, how many are seen, up to the
# lintel, and up to their own broken end
ROOF, ROOF_FROM, ROOF_WIDE, WHOLE_WIDE = 40, 816, 222, 246
# a stone that stood alone over them: its rows, its columns
ALONE = slice(0, 9), slice(108, 117)
# from which row on, and till which, those courses go over from the wall's own brown to the hall's jade: in the
# ride they stand before that wall. How much of their colour is left in the brown, and that brown
TURNS, KEPT, BROWN = (8, 42), 0.3, np.array((0.8, 0.6, 0.47))
# nothing on them is lighter than this there: no pale rim on a stone the day does not reach
NO_LIGHTER = 92
# the blocks of theirs that lie over the lintel's broken end, one further out than the other, their rows and
# columns, so that the one stone is bonded into the other
BONDED = (slice(0, 28), slice(194, 219)), (slice(12, 27), slice(219, 245))
# how far down the lintel reaches, from its left end, broken away under the roof, to its right one
CHIPPED = (1, 5, 10, 11, 9, 15, 21, 21, 17, 13, 19, 22)
# the light on it in the chamber, and the columns from the roof's shade to where the noon reaches it
SUNLIT, SHADED, PASSES = np.array((1.0, 0.88, 0.62)), np.array((0.5, 0.66, 0.6)), (4, 44)
# the rows by which it has gone from the ride's dark into the hall's light
OUT_OF_THE_DARK = 6
# its last row against the chamber, and what it throws on the stones under it: how much, row by row
UNDERSIDE, SHADOW, INK = 0.62, (150, 96, 48), (14, 34, 36)


def courses():
    """The roof's uppermost courses, out of the wall's brown into the hall's jade."""
    out = np.asarray(crown(ROOF)).astype(float)[:, ROOF_FROM:ROOF_FROM + WHOLE_WIDE]
    out[ALONE] = 0
    share = np.clip((TURNS[1] - np.arange(ROOF)) / (TURNS[1] - TURNS[0]), 0, 1)[:, None, None]
    grey = (out[..., :3] @ GREY)[..., None]
    held = np.minimum(1, NO_LIGHTER / np.maximum(grey, 1))
    brown = (grey * (1 - KEPT) + out[..., :3] * KEPT) * held * BROWN
    out[..., :3] = brown * share + out[..., :3] * (1 - share)

    return out


def roofed(sheet, deep):
    """The drain's roof before the last courses of `sheet`, the wall that stands on it."""
    roof = courses()[:, :ROOF_WIDE]
    solid = roof[..., 3] > 0
    sheet[deep - ROOF:deep, :ROOF_WIDE][solid] = roof[solid][:, :3]

    return sheet


def bonded(sheet, deep):
    """Two blocks of that roof over the lintel's end, which comes out from behind them."""
    roof = courses()
    for rows, columns in BONDED:
        block = roof[rows, columns]
        solid = block[..., 3] > 0
        sheet[deep - ROOF + rows.start:deep - ROOF + rows.stop, columns][solid] = block[solid][:, :3]

    return sheet


def in_the_hall(foot, gain):
    """The lintel in the chamber's light: `gain` is what the ride's dark left of each of its rows."""
    bare = np.clip(foot / gain[:, None], 0, 255)
    grey = (bare @ GREY)[..., None]
    # the well's stone was painted red; the hall's is ochre
    ochre = grey * 0.62 + bare * 0.38
    columns, rows = np.arange(foot.shape[1]), np.arange(len(foot))
    sun = np.clip((columns - PASSES[0]) / (PASSES[1] - PASSES[0]), 0, 1)[None, :, None]
    out = np.clip(rows / OUT_OF_THE_DARK, 0, 1)[:, None, None]

    return foot * (1 - out) + ochre * (SHADED + (SUNLIT - SHADED) * sun) * out


def lap(foot, gain, lintel_from):
    """The lintel's rows under the wall's foot, chipped along the folds of its carving, and its shadow."""
    kept = np.zeros(foot.shape[:2], bool)
    kept[:, lintel_from:] = chipped(foot[:, lintel_from:])
    part = in_the_hall(foot, gain)
    part[kept & ~np.vstack([kept[1:], np.zeros((1, kept.shape[1]), bool)])] *= UNDERSIDE
    out = np.zeros((len(foot) + len(SHADOW), foot.shape[1], 4))
    out[:len(foot)][kept] = np.dstack([part, np.full(kept.shape, 255)])[kept]
    ends = kept.sum(0)
    for down, much in enumerate(SHADOW):
        columns = np.flatnonzero(ends)
        out[ends[columns] + down, columns] = (*INK, much)

    return Image.fromarray(out.round().astype(np.uint8))


def chipped(stone):
    """The lintel's underside along the folds of its own carving, where pieces of it have come away."""
    rows, columns = np.indices(stone.shape[:2])
    wanted = np.interp(columns, np.linspace(0, stone.shape[1], len(CHIPPED)), CHIPPED)

    return cheapest_way(1 + np.clip(stone @ GREY - 24, 0, 60) * 0.3 + np.abs(rows - wanted) * 0.7)
