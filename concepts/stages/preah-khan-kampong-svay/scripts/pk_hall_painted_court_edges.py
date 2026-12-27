"""The four edges in the still water of the flooded court, where a darker tone began on one ruled row: strokes of either tone lie
in the other there, each as long as one that is painted in that water."""
import numpy as np

from pk_hall_painted_court_water import STEPS
from pk_wall_painted_cut import LUMA

# these columns of the layer are on the screen of the split tower, which is approved: they stay as they are
KEPT = ((70, 130), (439, 456))
# how many rows over and under an edge that goes
OVER = 3
# for each row beside an edge, 3 over it to 2 under it, the row of the layer whose strokes it takes, at one edge after the other:
# the nearer to the edge, the more of them there are
STROKES = {-3: (145, 159, 139, 150), -2: (149, 140, 152, 146), -1: (148, 134, 160, 136),
           0: (136, 148, 134, 142), 1: (153, 151, 149, 140), 2: (157, 145, 159, 143)}
# they lie so many columns further at each next edge and row, so nothing stands over its own copy; a shorter one is a crumb
FURTHER, SHORTEST, LIGHTER = (97, 31), 6, 3


def strokes_on(layer, row):
    light = layer[row, :, :3] @ LUMA
    lit = np.concatenate([[False], light - np.median(light) > LIGHTER, [False]])
    on = np.zeros(len(light), bool)
    for first, past in np.flatnonzero(np.diff(lit)).reshape(-1, 2):
        on[first:past] = past - first >= SHORTEST

    return on


def unruled(layer, higher, lower, painted):
    """`higher`, `lower`: the same layer with its edges `OVER` rows higher and lower. `painted`: whose strokes they take."""
    out, free = layer.copy(), np.ones(layer.shape[1], bool)
    for first, past in KEPT:
        free[first:past] = False

    for at, (edge, _) in enumerate(STEPS[1:]):
        for beside, rows in STROKES.items():
            taken = np.roll(strokes_on(painted, rows[at]), FURTHER[0] * at + FURTHER[1] * beside) & free
            out[edge + beside, taken] = (higher if beside < 0 else lower)[edge + beside, taken]

    return out
