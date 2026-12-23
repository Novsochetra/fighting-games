"""The lamps round the squeeze on the stones over it, in the ambers the wall takes (bm_scene_pass_amber.py). They burn
under the heap, so a block has them on what it turns down to them: its lower lip in gold, two or three rows over that in
copper, and none on the rest of its face. The higher in the heap, the thinner that lip is.
"""
import numpy as np
from scipy.ndimage import find_objects, label

from bm_scene_pass_amber import STEPS, WEIGHTS, in_amber, steps_of
from bm_scene_pass_things import looked_at
from bm_scene_pass_vault import seen

# (offset, row, how far it reaches): the pole before the squeeze and the lamp on the blocks past it
FROM = ((588, 138, 74), (677, 163, 76))
# how much of the light a pixel has by how many pixels in from its block's lip it lies
LIP = (1.0, 0.86, 0.6, 0.34, 0.16)
# a lip shorter than this is a crumb's, and would be a loose speck of gold
SHORT = 130
# a lit lip no wider than this runs up the end of a stone, and reads as a leg and not as an underside
NARROW = 9
# a lower lip is dark only for the day over it: the stone a lamp under it finds there is this at the least
FOUND = np.array((70, 100, 124.))
# darker than this is a line or a gap, and nothing's
DARK = 0.1


def depth(names, flame, left, top):
    """How many pixels in from the edge its block turns to the flame each pixel is, len(LIP) for more."""
    y, x = np.indices(names.shape).astype(float)
    across, down = flame[0] - left - x, flame[1] - top - y
    far = np.maximum(np.hypot(across, down), 1)
    # what looks down has it first: the lamps burn under the heap
    way = (np.maximum(down / far, 0.72), across / far * 0.7)
    out = np.full(names.shape, len(LIP))
    for deep in range(len(LIP), 0, -1):
        out[looked_at(names, way, deep) != names] = deep - 1

    return out


def amber_on(drawing, names, left, top):
    """Which step of the lamps' light every pixel of a drawing takes, 0 for none."""
    solid, rgb = ~np.isnan(drawing.light), seen(drawing)[..., :3].astype(float)
    y, x = np.indices(solid.shape)
    size = np.maximum(np.bincount(names.ravel()), 1)
    much = np.array((*LIP, 0))
    share = np.zeros(solid.shape)
    for at, row, reach in FROM:
        far = np.hypot(row - top - y, at - left - x) / reach
        middle = np.bincount(names.ravel(), far.ravel()) / size
        near = np.clip(1.24 - 0.5 * far - 0.5 * middle[names], 0, 1)
        share = np.maximum(share, near * much[depth(names, (at, row), left, top)])

    moss = (rgb[..., 1] > rgb[..., 2] + 6) & (rgb[..., 1] > rgb[..., 0] + 6)
    face = solid & (rgb @ WEIGHTS > DARK) & ~moss & (names > 0) & (size[names] > SHORT)

    return undersides(np.where(face, np.minimum(steps_of(share), STEPS - 1), 0))


def undersides(level):
    """The light without what of it is only a strip up a block's end or a speck."""
    names, _ = label(level > 0, np.ones((3, 3)))
    for i, (_, across) in enumerate(find_objects(names), 1):
        if across.stop - across.start <= NARROW:
            level[names == i] = 0

    return level


def in_lamplight(drawing, step):
    """The drawing with that much of the lamps on it."""
    out = seen(drawing)
    stone = np.maximum(out[..., :3], FOUND * (step / STEPS)[..., None])
    out[..., :3] = in_amber(stone, step, glows=True)

    return out, step > 0
