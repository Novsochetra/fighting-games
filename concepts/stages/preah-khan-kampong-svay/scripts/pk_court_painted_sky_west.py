"""The foot of the storm left of the Garuda Court's wall, seen over the moat on the way in. The plate has the open part of `court-scene` there
to and fro, so cloud and mirrored cloud made a tent. Here its foot goes on in lengths that hardly rise or fall, and the streaks over it are
those of `gal-far`, which all lean one way, in this evening's own tones. What the fight's screen shows stays to the pixel.

    from pk_court_painted_sky_west import leaning
"""
import numpy as np

from pk_hall_painted_seam import beside_along
from pk_wall_painted_cut import LUMA, painting

# the columns of the plate that have the open part as it is painted, and the rows hidden by the cornice in the fight
OPEN, ROWS = (108, 238), (42, 62)
# the new foot: its first column, how many it shares with what is beside it, and the columns of the open part it is made of, in turn
FIRST, SHARED = 206, 26
RUNS = ((70, 108), (107, 40), (41, 108))
# the storm's own tones there are redder than this over its last dark row, and nothing under that is as dark
LIT, DARK = 137, 150
# the streaks of `gal-far`: the painting, its first column, how many rows it stands lower, the red of its dark and of its light tone,
# and how much of a streak a pixel has to be
STREAKS, ACROSS, LOWER, REDS, LEAST = 'gal-far', 194, 33, (62, 112), 0.3
STREAK, STREAK_HIGH, HIGH_UNTIL = (159, 85, 60), (149, 79, 58), 45
# two wisps in the gold whose mirrored ones stay: their rows and columns
WISPS = ((58, 66, 214, 264), (65, 74, 138, 224))


def feet(open_part):
    """The last dark row of the storm in every column."""
    dark = open_part[40:66, :, 0] < DARK

    return 40 + len(dark) - 1 - dark[::-1].argmax(0)


def plain(plate, row):
    """The tone of the storm between its streaks."""
    tones = plate[row, OPEN[0] + 12:OPEN[1]]

    return np.median(tones[tones[:, 0] <= np.percentile(tones[:, 0], 45)], 0)


def foot(plate):
    part, (top, low) = plate[:, slice(*OPEN)], ROWS
    columns = np.concatenate([np.arange(first, past, 1 if past > first else -1) for first, past in RUNS])
    art = painting(STREAKS)[top + LOWER:low + LOWER, ACROSS:ACROSS + len(columns), 0]
    share = np.clip((art - REDS[0]) / (REDS[1] - REDS[0]), 0, 1)
    out, ends = part[top:low, columns].copy(), feet(part)[columns]

    for row in range(top, low):
        over, dark = row < ends - 2, plain(plate, row)
        out[row - top, over & (out[row - top, :, 0] >= LIT)] = dark
        on = over & (share[row - top] > LEAST)
        lit = np.array(STREAK_HIGH if row < HIGH_UNTIL else STREAK)
        out[row - top, on] = dark + (lit - dark) * share[row - top, on, None]

    return out


def without_wisps(plate):
    out = plate.copy()
    for top, low, left, past in WISPS:
        for row in range(top, low):
            ends = out[row, [left - 1, past]]
            out[row, left:past] = ends[0] + (ends[1] - ends[0]) * np.linspace(0, 1, past - left)[:, None]

    return out


def leaning(whole):
    plate, (top, low) = whole[..., :3], ROWS
    out = without_wisps(plate)
    for new, first in ((foot(plate), FIRST), (out[top:low], None)):
        left = out[top:low, :FIRST + SHARED] if first else joined
        joined, _ = beside_along(left, new if first else new[:, left.shape[1] - SHARED:], SHARED)
    out[top:low] = joined

    colours = np.unique(plate.reshape(-1, 3), axis=0)
    changed = np.abs(out - plate).max(-1) > 0
    out[changed] = colours[((out[changed][:, None] - colours) ** 2 @ LUMA).argmin(1)]

    return np.dstack([out, whole[..., 3:]])
