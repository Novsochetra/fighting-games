"""The passages' ground as their light and their wall need it: floors, vault, the floors that are left over
the two cellars, and where every lamp burns. The game's own is in 24-beng-mealea-passages-rock.js and
24-beng-mealea-lamps.js; every x is an offset from the zone's left wall."""
import numpy as np

from bm_scene_pass_parts import LEFT, WIDE

ROAD = 184


def at(column):
    return column * 16 + 4


# (from the column, the floor's rise)
FLOORS = (
    (-10, 32), (5, 24), (6, 16), (15, -16), (21, -8), (22, 0), (24, 8), (25, -8), (29, 0), (31, -8), (36, 0), (39, -8), (40, -16), (42, 0), (43, 8), (44, -8), (53, 40),
    (58, 24), (59, 8), (60, -16), (62, 0),
)
# what is left of a floor over a cellar: (from, past the last), its top 40 over the road and 8 deep
SLABS, SLAB_TOP, SLAB_DEEP = ((25, 29), (31, 36), (44, 50)), 40, 8
# where the wall is open under them: (from, to, its top row); where the day falls through both floors it is whole,
# or the windows of the far gallery would slide past behind the beam
CELLARS = ((404, 462, 164), (518, 580, 164), (708, 852, 164))
# and where the gallery stands on piers in the water, and what the cellars' paving has broken into
UNDERCUT, WATER = ((116, 148), (164, 228), (868, 916)), 188
# the water of the sunken floor: from, to, its first row
FLOOD = 244, 356, 187
# the drain that runs on under the hoist's hall, from the basin its stair fell into, as far as the heap that shuts it
DRAIN, DRAIN_ROOF, DRAIN_WATER = ((1012, 1060),), 188, 196
BROKEN, LOW_WATER = ((404, 452), (500, 564), (724, 772), (788, 836)), 204
# the vault: (from, past the last, its underside's rise)
VAULT = (
    (6, 7, 152), (7, 9, 144), (9, 14, 136), (14, 15, 144), (18, 19, 144), (19, 21, 128), (21, 23, 136), (23, 25, 152), (29, 35, 152),
    (35, 36, 120), (36, 37, 88), (37, 38, 64), (38, 43, 48), (43, 44, 72), (44, 47, 136), (47, 52, 144), (54, 57, 144), (57, 60, 136), (60, 61, 144),
)
# the blocks that slid under it: their picture's left edge and top, its size, and its foot across it
SLID_AT, SLID = (640 - 85, 34), (170, 106)
# how many rows its picture goes on over that, for the stones that are jammed between it and the vault
SLID_OVER = 24
SAGS = ((0, 14), (14, 26), (28, 42), (44, 74), (62, 95), (92, 99), (118, 97), (134, 78), (150, 52), (168, 24))
# where the day comes over the course that held, onto the stones that slid
DAY = (604, 64)
# each lamp's flame: its offset and its row
LAMPS = ((133, 122), (237, 106), (370, 163), (588, 138), (677, 163), (861, 86), (951, 130))


def columns():
    return np.arange(WIDE) + LEFT


def floor_rows():
    starts, rises = np.array(FLOORS, float).T

    return ROAD - rises[np.searchsorted(at(starts), columns(), side='right') - 1]


def underside():
    """How low the stone over the gallery comes, a row for each column; 0 where it is open."""
    x, out = columns(), np.zeros(WIDE)
    for first, last, rise in VAULT:
        out[(x >= at(first)) & (x < at(last))] = ROAD - rise

    left, top = SLID_AT
    across, rows = np.array(SAGS).T
    here = (x >= left) & (x < left + SLID[0])
    out[here] = np.maximum(out[here], top + np.interp(x[here] - left, across, rows))

    return out


def slab_over():
    """Which columns have one of the left floors over them."""
    x = columns()

    return np.logical_or.reduce([(x >= at(first)) & (x < at(last)) for first, last in SLABS])
