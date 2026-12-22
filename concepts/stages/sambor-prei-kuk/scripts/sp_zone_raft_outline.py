"""Where the Old Moat's ruins stand: the outer embankment the ferry leaves, a heap of fallen blocks, the
older crossing's spans at their own heights and its end crumbling into the water. Masks for
sp_zone_raft_mass.py, x from the zone's left wall.
"""
import numpy as np

from sp_zone_raft_mass import corbel
from sp_zone_raft_rubble import broken_back, slid

# where the water meets stone at the ruins' depth, between the far water (166) and the lake (186)
WATER = 179
# the ruins are painted from this far left of the zone's start (`shiftX` in the scene)
LEAD = 270
WIDTH = 1310


def block(solid, left, right, top, bottom=WATER):
    solid[top:bottom + 1, left + LEAD:right + LEAD] = True


def opening(voids, left, width, tall, foot=WATER):
    corbel(voids, left + LEAD, width, foot + 1, tall)


def stair(solid, left, tread, rises):
    # steps up from the water to the right, a tread wide and 8 rows a rise
    for i, top in enumerate(rises):
        block(solid, left + i * tread, left + (i + 1) * tread + 2, top)


def slope(solid, left, right, tops, seed):
    slid(solid, left + LEAD, right + LEAD, tops, WATER, seed)


# the culvert by the near landing, every span's opening, and those by the far landing, choked with fallen stone so no water shows through land
LANDING = (92, 34, 26)
OPEN = ((556, 32, 24), (664, 30, 20))
CHOKED = ((786, 50, 24), (900, 30, 34))

# the recess for a lamp, left of where the landing's bell hangs: its first column, how wide, how tall, its foot
LAMP = (-24, 26, 27, 139)

# blocks lying loose: (middle, rows over the water, wide, tall, tilt), the furthest first
LOOSE = [
    (166, 26, 13, 9, -12), (188, 6, 14, 10, 10), (200, 0, 13, 9, -7), (216, 0, 14, 8, 14), (236, 0, 10, 6, -10),
    (330, 0, 13, 9, -12), (344, 6, 13, 9, 8), (392, 0, 14, 9, 12), (404, 0, 10, 6, -9), (381, 5, 12, 9, -6),
    (506, 0, 12, 7, -8), (520, 0, 14, 10, 10), (612, 12, 13, 9, 14), (606, 0, 14, 10, -5), (622, 0, 15, 10, 8), (638, 0, 11, 7, -14),
    (712, 0, 13, 8, 11), (728, 0, 14, 10, -6), (740, 8, 13, 9, 9), (752, 0, 15, 11, 4), (766, 7, 12, 9, -13),
    (978, 7, 13, 9, 13), (990, 0, 14, 10, -6), (1006, 0, 13, 8, 12), (1022, 0, 11, 7, -9),
]


def walls():
    # as they stood, and the openings through them
    solid = np.zeros((216, WIDTH), bool)
    voids = np.zeros_like(solid)

    # the outer embankment the ferry leaves: a high terrace, a lower one with the culvert, its blocks
    # tumbled into the water where the landing was cut
    block(solid, -120, 84, 104)
    block(solid, 84, 98, 124)
    block(solid, 60, 156, 140)
    slope(solid, 156, 206, (148, 176), 2)

    # a heap of blocks fallen off the old crossing, one still standing on another
    slope(solid, 334, 346, (170, 160), 5)
    block(solid, 346, 372, 150)
    block(solid, 352, 366, 138)
    slope(solid, 372, 394, (160, 176), 6)

    # the older crossing: spans at their own heights, one fallen in, its piers standing over the gaps
    stair(solid, 528, 7, (150, 140))
    block(solid, 542, 600, 138)
    slope(solid, 600, 632, (152, 176), 8)
    block(solid, 632, 660, 128)
    block(solid, 660, 702, 146)
    slope(solid, 734, 772, (172, 156), 9)
    block(solid, 772, 850, 140)
    stair(solid, 850, 12, (132, 124, 118))
    block(solid, 886, 960, 110)

    # its end crumbles into steps and blocks lying in the water
    stair(solid, 960, 12, (126, 142))
    slope(solid, 984, 1014, (156, 177), 11)
    opening(voids, *LAMP)
    for left, width, tall in (LANDING, *OPEN, *CHOKED):
        opening(voids, left, width, tall)

    return solid, voids


def outlines():
    whole, voids = walls()

    return whole, broken_back(whole, voids, seed=4), voids
