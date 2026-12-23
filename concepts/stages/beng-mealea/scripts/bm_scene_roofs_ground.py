"""How the floor of the cold gallery under the Gallery Roofs lies, once for all that is painted of it: its
walk lines, where it has fallen in and where it hangs over the drowned crypt. Places are the zone's own
columns of pixels and the screen's rows; the spec's floors and hollows say the same (roofs-ground.js)."""
from dataclasses import dataclass

from bm_scene_roofs_masonry import OTHER, STONE

DOWN = 216


@dataclass(frozen=True)
class Mass:
    """A stretch of floor: from its left to its right, the row it is walked on, and the row its stone ends
    on in the air, or the screen's last."""
    left: int
    right: int
    top: int
    foot: int = DOWN


# the heap in the first bay, the floor over the crypt, the landing where it has fallen in, the shrine's
# plinth, the rain water's bed and the steps of the second bay
GALLERY = (
    Mass(192, 208, 184), Mass(208, 224, 168), Mass(224, 256, 152), Mass(256, 272, 168), Mass(272, 288, 176),
    Mass(288, 336, 176, 184), Mass(336, 352, 176, 192), Mass(352, 368, 192), Mass(368, 416, 200), Mass(416, 432, 192),
    Mass(432, 448, 184, 192), Mass(448, 496, 176, 184), Mass(496, 512, 176), Mass(512, 608, 200),
    Mass(608, 640, 184), Mass(640, 656, 168), Mass(656, 672, 184),
)
# the store under the camp, from the second bay to where its roof has fallen in
CAMP = (Mass(672, 688, 200), Mass(688, 816, 192), Mass(816, 880, 200))
# what of it is laid in courses: [left, top, right, foot, how light]
GALLERY_WALLS = (
    (272, 183, 288, DOWN, 2.6), (496, 183, 512, DOWN, 2.6), (512, 207, 608, DOWN, 2.5), (608, 191, 672, DOWN, 2.6), (640, 175, 656, 191, 2.9),
)
CAMP_WALLS = ((672, 207, 880, DOWN, 2.5), (688, 199, 816, 207, 2.8))
# where he walks on the fallen stones themselves and no paving is left
TUMBLED = (192, 272), (352, 432)

# laid by hand: [left, top, right, foot, how light, its ink, the end it broke at], the farther ones first.
# What he sets his foot on in the first bay; the rest of that heap is in bm_scene_roofs_tumble.py
HEAP_TOPS = (
    (189, 184, 213, 204, 2.6, STONE, -1), (257, 168, 274, 184, 3.1, STONE, 0), (206, 168, 227, 184, 3.3, STONE, 0),
)
CORNICE = (222, 152, 258, 168)
# and what has come down with the floor, tipped against each other in the flood: the landing and its steps
LANDING = (
    (344, 208, 370, 219, 1.8, STONE, 0), (388, 211, 408, 219, 1.9, OTHER, 0), (427, 206, 441, 219, 1.8, STONE, 0),
)
LANDING_TOPS = (
    (350, 192, 371, 211, 2.8, STONE, -1), (366, 200, 394, 218, 3.0, STONE, 0), (393, 200, 418, 213, 2.6, STONE, 0), (413, 192, 433, 210, 2.9, STONE, 1),
)
# the corbels that carry the paving over the crypt, out from the pier at each side
CORBELS = (
    (287, 183, 306, 191, 2.5, STONE, 0), (287, 190, 297, 199, 2.2, STONE, 0), (305, 183, 317, 188, 2.0, STONE, 1),
    (333, 183, 353, 194, 2.7, STONE, 1), (322, 183, 336, 187, 2.0, OTHER, -1),
    (430, 191, 447, 197, 2.2, STONE, -1), (446, 183, 461, 191, 2.6, STONE, -1), (468, 183, 482, 187, 2.0, STONE, -1),
    (479, 183, 498, 192, 2.5, STONE, 0), (487, 191, 498, 201, 2.2, STONE, 0),
)
# what is laid by hand, and whether he walks on it
BY_HAND = ((HEAP_TOPS, True), (LANDING, False), (LANDING_TOPS, True), (CORBELS, False))

# the row the crypt's water stands on, and the crypt from end to end
FLOOD, CRYPT = 206, (280, 504)


def levels(masses):
    """The walk lines: stretches side by side on one row are one line, [left, right, row]."""
    found = []
    for mass in masses:
        if found and found[-1][2] == mass.top and found[-1][1] == mass.left:
            found[-1][1] = mass.right
        else:
            found.append([mass.left, mass.right, mass.top])

    return found


def top_at(masses, x):
    """The walk line over a column, or the screen's last row where none of them is."""
    return next((mass.top for mass in masses if mass.left <= x < mass.right), DOWN)
