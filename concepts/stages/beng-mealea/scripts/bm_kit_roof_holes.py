"""Where the carved stones of a roof are gone: the plain corbel blocks that bore them lie back in the
hole, dark along the edge over them, and the ribs that broke off below show their pale break."""
import numpy as np

from bm_kit_matter import noise
from bm_kit_pass_bond import bond
from bm_kit_pass_faces import tones_of
from bm_kit_roof_light import COOL, WARM

COURSES = (11, 9, 12, 10, 13, 9, 11, 12, 10, 11, 9, 13, 10, 12, 11, 9, 12, 10, 13, 11, 9, 12, 7)
CORBELS = dict(wides=(13, 27), split=0, deep=0.1, slipped=0.14)
BARE = dict(base=3.0, own=0.45, damp=0, patch=0.6, light=1.7, low=1.0, joint=0.3, tight=0.1, kinds=(0.6, 0.1, 0.1, 0.1, 0.1, 0))


def holes(size, places, seed):
    """`places` are (x, y, how far across, how far down)."""
    width, height = size
    y, x = np.mgrid[0:height, 0:width]
    rough = noise(size, (5, 4), seed)
    out = np.zeros((height, width), bool)
    for middle, row, across, down in places:
        out |= np.maximum(np.abs(x - middle) / across, np.abs(y - row) / down) + rough * 0.34 < 1

    return out


def holed(tones, band, places, seed):
    gone = holes(tones.shape[::-1], places, seed)
    blocks = tones_of(bond(tones.shape[::-1], COURSES, CORBELS, seed + 1), BARE, seed + 2)
    depth = np.cumprod([np.roll(gone, by, 0) & gone for by in range(1, 5)], 0).sum(0)
    blocks = np.select([depth < 2, depth < 4, ~np.roll(gone, 1, 1)], [0.4, blocks - 1.1, 0.5], blocks)
    fresh = ~gone & np.roll(gone, 1, 0)

    return np.where(gone, blocks, np.where(fresh, tones + 1.3, tones)), np.where(gone, np.where(depth >= 4, WARM, COOL), band)
