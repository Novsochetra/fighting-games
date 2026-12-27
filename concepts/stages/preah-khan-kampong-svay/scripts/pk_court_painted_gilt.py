"""The evening on the edges of the great wall of the Garuda Court: the gold pixels that `court-scene` has along its hole, its torn end
and its broad stump, each where it is painted, in three tones, and none beside a joint."""
import numpy as np

from pk_court_painted_cut import SCENE, SCREEN
from pk_wall_painted_cut import LUMA, painting, solid
from pk_wall_painted_stones import moved

# the edge's three tones, and how light the painted pixel is from which each begins
TONES, TONES_AT = ((160, 88, 42), (212, 118, 42), (242, 154, 60)), (0, 118, 150)
# an edge pixel has another colour than the sky two steps out, by so much. A dim one is the stone's own last: as warm as this where it
# looks at the evening, and as light as that where it turns its back on it
APART, WARM, LIT = 36, 125, 82
# a stone beside the edge that is no lighter than this is a joint
JOINT_LIGHT = 48


def of_the_evening(air):
    """Every gold pixel of the painting: those that lie before the stone, in the mask of the sky, and the last of the stone itself."""
    art = painting(SCENE)
    before = air & moved(~air, (0, 1)) & (np.abs(art - np.roll(art, -2, 1)).sum(-1) > APART)
    ahead = moved(air, (0, -1)) & (art[..., 0] - art[..., 2] > WARM)
    behind = moved(air, (0, 1)) & (art @ LUMA > LIT)

    return before, ~air & (ahead | behind)


def gilded(on, air, shift):
    """A picture of the screen with that gold on it. `air`: the sky of the painting; `shift`: how far the picture is moved from it."""
    step, light = shift[::-1], painting(SCENE) @ LUMA
    before, last = (moved(one, step)[:SCREEN[0], :SCREEN[1]] for one in of_the_evening(air))
    tones = np.array(TONES, float)[np.searchsorted(TONES_AT, moved(light, step), 'right') - 1]

    stone, out = solid(on) & (on[..., :3] @ LUMA > JOINT_LIGHT), on.copy()
    own = before & moved(stone, (0, 1)) | last & stone
    out[own] = np.dstack([tones, np.full(tones.shape[:2], 255.0)])[own]

    return out
