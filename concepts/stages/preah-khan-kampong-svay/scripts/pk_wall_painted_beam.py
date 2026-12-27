"""The one great light: the beam that falls through the hole of the painted screen, as `wall-scene-d` has it, taken off the
dark it was painted on, so that it lies on whatever stands there."""
from functools import cache

import numpy as np

from pk_wall_painted_cut import FIRST, LUMA, SCENE, painting, sheet, solid

# the beam in the painting, from its head to the row its heap begins on, and where that box lies on the screen
BOX, AT = (224, 117, 290, 172), (204, 126)
# right of the beam only the dark wall, from this row on: higher up a stone of the lip stands there
DARK, DARK_FROM = slice(284, 290), 128
# left of this line and right of that one is no light of the beam: (column at the first row, at the last)
LEFT_OF, RIGHT_OF = (268, 224), (282, 284)
# it goes on down to the floor, leaning as it did: how many rows more, columns to a row
MORE, LEAN = 22, 0.6
FAINTEST = 7
# it comes out from under the broken top of the far wall: so many rows of that stay dark against the sky
RIM = 2
# the light of the beam's middle; how dark a tone is that takes nothing of it, so that a stone keeps its edges and its
# carving, how light one that takes the most, and how much that is
FULL, DARKEST, PALE, MOST = 150, 45, 110, 0.8


@cache
def light():
    """What the beam adds to every pixel of the screen."""
    x0, y0, x1, y1 = BOX
    art = painting(SCENE)
    dark = np.median(art[np.maximum(np.arange(y0, y1), DARK_FROM), DARK], 1, keepdims=True)
    adds = np.maximum(art[y0:y1, x0:x1] - dark, 0)
    columns = np.arange(x0, x1)
    for row, (left, right) in enumerate(zip(np.linspace(*LEFT_OF, y1 - y0), np.linspace(*RIGHT_OF, y1 - y0))):
        adds[row, (columns < left) | (columns > right)] = 0
    adds[adds.max(-1) < FAINTEST] = 0

    on = sheet()[..., :3]
    left, top = AT[0] - FIRST, AT[1]
    on[top:top + y1 - y0, left:left + x1 - x0] = adds
    foot = top + y1 - y0
    for step in range(MORE):
        on[foot + step] = np.roll(on[foot - 1], -round((step + 1) * LEAN), 0)

    return on


def under_the_rim(on):
    """What has so much stone over it."""
    return np.all([np.roll(solid(on), step, 0) for step in range(1, RIM + 1)], 0)


def in_the_beam(on, kept=1.0):
    """A sheet of the screen with the beam on whatever is solid. `kept`: how much of a stone's own light and shade is still
    seen in the full light; on the far wall little, so that the shaft is whole. On what lies in it, the dark stays dark."""
    adds, out = light(), on.copy()
    full = np.minimum(adds.max(-1, keepdims=True) / FULL, 1)
    catches = np.interp(on[..., :3] @ LUMA, (DARKEST, PALE), (0, MOST))[..., None] if kept == 1 else 1
    out[..., :3] = np.minimum(out[..., :3] * (1 - full * (1 - kept)) + adds * catches, 252) * solid(on)[..., None]

    return out
