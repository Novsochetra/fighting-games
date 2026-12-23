"""The fig's roots that go down with him through both floors, each one line from the ridge to where it
ends, gold as long as the evening is on it."""
import numpy as np

from bm_scene_fall_light import LEFT, TOP, blank
from bm_scene_roofs_roots import COLD_ROOT, DAY_ROOT, root

# how thick each is at its head and at its tip, and the way it takes, [x, row]
ROOTS = (
    (8, 3, [(-48, 156), (-41, 178), (-44, 208), (-49, 254), (-39, 300), (-34, 344), (-43, 392), (-46, 430), (-38, 470), (-42, 506)]),
    (4, 1.4, [(-44, 160), (-43, 196), (-37, 232), (-27, 270), (-29, 318), (-23, 352)]),
    (3, 1, [(-49, 256), (-58, 290), (-55, 322), (-62, 352)]),
    (3, 1.2, [(-34, 345), (-26, 376), (-30, 418), (-25, 452)]),
    (6, 2.4, [(48, 156), (46, 184), (41, 222), (47, 252), (36, 282), (30, 324), (36, 366), (50, 398), (52, 440), (46, 478), (50, 500)]),
    (3, 1, [(46, 166), (38, 200), (34, 236), (40, 262)]),
    (3, 1, [(33, 330), (22, 356), (25, 384)]),
    (3, 1, [(50, 398), (60, 430), (57, 458)]),
    (5, 1.4, [(204, 393), (200, 408), (208, 432), (203, 456), (209, 474)]),
    (3, 1, [(203, 408), (194, 430), (197, 450)]),
    (4, 1.2, [(292, 393), (296, 412), (289, 436), (294, 458)]),
    (3, 1, [(296, 414), (305, 438), (302, 452)]),
    (4, 1.2, [(-150, 262), (-146, 286), (-153, 312), (-148, 336)]),
    (3, 1, [(-143, 262), (-137, 282), (-140, 300)]),
    (3, 1, [(-214, 262), (-219, 290), (-213, 322)]),
    (3, 1, [(170, 262), (166, 284), (171, 304)]),
    (4, 1.2, [(312, 262), (317, 290), (310, 316), (314, 342)]),
)


def roots(rgb, own, light):
    """Each in the sun's ramp where a ray or the open ridge lights it, else in the cold one."""
    warm, cold = blank(), blank()
    for number, (head, tip, points) in enumerate(ROOTS):
        spots = [(x - LEFT, row - TOP) for x, row in points]
        for pixels, tones in ((warm, DAY_ROOT), (cold, COLD_ROOT)):
            root(pixels, spots, (head, tip), tones, 0.7, number + 60)

    there = warm[..., 3] > 0
    shade_beside(rgb, there)
    rows = np.arange(there.shape[0])[:, None] + TOP
    sunny = there & ((light > 0) | (rows < 214 + np.arange(there.shape[1]) % 7))
    rgb[there] = cold[there][:, :3]
    rgb[sunny] = warm[sunny][:, :3]
    own |= there


def shade_beside(rgb, there):
    """A root's own dark along its right, so it stands out from the wall behind it."""
    beside = np.pad(there, ((0, 0), (1, 0)))[:, :-1] & ~there
    rgb[beside] = rgb[beside] * 0.6 + np.array([15, 32, 51]) * 0.4
