"""What of the passages takes a lamp's light: all that stands near enough, and neither the water nor what lies behind."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS
from bm_scene_pass_light import slid_there
from bm_scene_pass_parts import LEFT, OVERSCAN, TALL, WIDE
from bm_scene_pass_rained import rained
from bm_scene_pass_road import BROKEN, DRAIN, DRAIN_WATER, FLOOD, LOW_WATER, ROAD, SLAB_DEEP, SLAB_TOP, UNDERCUT, WATER, floor_rows, slab_over, underside
from bm_scene_pass_seen import BREACH, FAR_DOOR
from bm_scene_pass_things import built, placed

# the shoring's posts and knees are what a raider stands before: from its picture's row under the beam down they stay as
# brown as they are, but for as many pixels of each one's left edge
SHORING, UNDER_BEAM, LEFT_EDGE = 'pass-shoring', 20, 3
# the still water under it, a mirror to the day and not to the lamp beside it: (from, to, its first row)
MIRRORS = (624, 667, 181), (667, 680, 186)


def takes_light():
    """Where there is something near enough to turn warm: the wall and what is before it, the floor, the vault."""
    y, x = np.arange(TALL)[:, None], np.arange(WIDE)[None] + LEFT
    near = np.asarray(Image.open(BACKDROPS / 'pass-wall.png').convert('RGBA'))[OVERSCAN:-OVERSCAN, :, 3] > 0
    near |= (y >= floor_rows()[None] - 1) | (y < underside()[None])
    near |= slab_over()[None] & (y >= ROAD - SLAB_TOP - 1) & (y < ROAD - SLAB_TOP + SLAB_DEEP + 4)
    for _, there in built():
        near |= there

    # the roof that slid has a light of its own along its underside (bm_scene_pass_underside.py)
    return near & ~slid_there() & ~wet()


def behind_him():
    """The shoring's posts and knees, and of those what is not a left edge."""
    posts = np.logical_or.reduce([there for file, there in placed() if SHORING in file])
    posts[:np.flatnonzero(posts.any(1))[0] + UNDER_BEAM] = False
    inner = posts.copy()
    for far in range(1, LEFT_EDGE + 1):
        inner[:, far:] &= posts[:, :-far]

    return posts, inner


def wet():
    """Where there is water, and the day it has from a door."""
    y, x = np.arange(TALL)[:, None], np.arange(WIDE)[None] + LEFT
    # water gives its lamps back in its own pictures (bm_scene_pass_water.py), and the day in the far door stays the
    # day's, and so does what of it lies on the water
    pools = [*((*bay, WATER) for bay in UNDERCUT), *((*bay, DRAIN_WATER) for bay in DRAIN), *((*bay, LOW_WATER) for bay in BROKEN), FLOOD]
    door = FAR_DOOR[0] - 1, FAR_DOOR[1] + 1, FAR_DOOR[2] - 2

    pooled = np.logical_or.reduce([(x >= first) & (x < last) & (y >= top) & (y < BREACH[3] + 24) for first, last, top in (*pools, *MIRRORS, door)])

    return pooled | rained()


def seen_through(seen):
    """Where nothing of the zone stands before the garden: a lamp laid on that turned it red. The gloom lies on nothing
    there, so it is the gloom's own colour."""
    gloom = np.asarray(Image.open(BACKDROPS / 'fx/pass-shade.png').convert('RGB')).astype(float)

    return np.abs(gloom[OVERSCAN:-OVERSCAN] - seen).max(-1) <= 2
