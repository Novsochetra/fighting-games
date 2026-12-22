"""The bank behind the Dry Forest's first steps, where the road ran level under bare air: boulders heaped as high as a
man against the great tree beside the door, its roots coming over them, a low place in the middle with a ledge the
resin tappers keep a lamp and a jar on, and a second, lower heap. In the trees' shade and a step dimmer than the road.

    dress/fo-rise.png       136 wide, laid `'behind'`; its last 2 rows are under the walk line, its ledge 13 over it
    dress/fo-tap-jar.png    a resin jar slung in a cord, for the tree or the ledge

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_rise.py
"""
import numpy as np

from sp_zone_forest_bank import ROOT_EDGE, hazed, turfed
from sp_zone_forest_boughs import limb
from sp_zone_forest_ink import ROOT, TEAL, canvas, chances, outlined, put, saved
from sp_zone_forest_leaves import COOL, SUNNY, hand, toned
from sp_zone_forest_stones import LATERITE, SANDSTONE, stone

WIDTH, HEIGHT = 136, 50
# (left, top, width, height, of laterite), the lowest course first
STONES = [
    (0, 38, 17, 11, True), (18, 35, 27, 14, False), (46, 38, 11, 11, True), (56, 36, 8, 13, False), (64, 35, 23, 14, True), (88, 39, 13, 10, False),
    (102, 36, 21, 13, True), (124, 41, 11, 8, False),
    (3, 25, 14, 15, False), (17, 27, 9, 10, True), (26, 22, 20, 15, True), (47, 25, 9, 7, True), (48, 30, 14, 10, False), (91, 27, 13, 14, True), (104, 31, 8, 7, False), (110, 29, 12, 9, False),
    (7, 13, 12, 13, True), (18, 17, 9, 11, False), (27, 8, 18, 15, False), (45, 15, 12, 11, True), (95, 18, 12, 11, False),
]
# the great tree's roots over the heap: (x, y, half its thickness)
ROOTS = [
    [(0, 12, 2.6), (10, 10, 2.4), (18, 15, 2.1), (21, 24, 1.8), (17, 33, 1.4), (20, 47, 0.8)],
    [(27, 9, 1.7), (41, 7, 1.6), (50, 13, 1.5), (56, 23, 1.3), (62, 30, 1.0), (61, 46, 0.6)],
    [(110, 24, 1.2), (118, 27, 1.1), (123, 35, 0.9), (121, 47, 0.6)],
]
KEPT, ROOT_KEPT = 0.72, 0.9
FERNS = [(33, 8, 5, SUNNY), (28, 9, 4, SUNNY), (38, 9, 3, COOL), (66, 34, 3, COOL), (99, 18, 5, SUNNY), (104, 19, 3, COOL), (128, 40, 3, COOL)]
CLAY = ['d0986c', 'a86c4c', '80503e', '5a4240', '3c464a']


def rise():
    chance = chances(93)
    array = canvas(WIDTH, HEIGHT)
    for left, top, width, height, red in STONES:
        for x in range(left, min(WIDTH, left + width + 1)):
            for y in range(top + 2, min(HEIGHT, top + height + 1)):
                put(array, x, y, TEAL[4])

        stone(array, (left, top), (width, height), chance, LATERITE if red else SANDSTONE)

    outlined(array, TEAL[4], sides=((1, 0), (-1, 0)))
    turfed(array, chance)
    for x, y, tone, ramp in FERNS:
        hand(array, (x, y), toned(ramp, tone), chance, down=-np.pi / 2, long=9, spread=2.6)

    root = canvas(WIDTH, HEIGHT)
    for seed, points in enumerate(ROOTS):
        limb(root, points, seed + 4)

    hazed(array, KEPT)
    solid = root[..., 3] > 0
    root[solid & (root[..., :3].sum(axis=-1) < 100), :3] = ROOT_EDGE
    hazed(root, ROOT_KEPT)
    array[solid] = root[solid]

    return array


def tap_jar(width=15, height=26):
    """a round jar in a cord sling, a drip of set resin down its lit side"""
    array = canvas(width, height)
    middle = width // 2
    for y in range(13):
        reach = round(5 * y / 13)
        put(array, middle - reach, y, ROOT[1])
        put(array, middle + reach, y, ROOT[3])

    for i, half in enumerate((3, 4, 3, 4, 5, 6, 6, 6, 5, 4, 3)):
        for dx in range(-half, half + 1):
            turn = dx / half + i * 0.05
            tone = 1 if turn < -0.75 else 0 if turn < -0.2 else 1 if turn < 0.3 else 2 if turn < 0.75 else 4
            put(array, middle + dx, 13 + i, CLAY[tone if i != 2 else 3])

    for x, y, tone in ((-3, 15, 0), (-3, 16, 0), (-2, 16, 1), (-3, 17, 1), (0, 14, 0), (0, 15, 1)):
        put(array, middle + x, y + 1, ('f0dca4', 'd0b478')[tone])

    return outlined(array, TEAL[4])


if __name__ == '__main__':
    saved(rise(), 'dress/fo-rise.png')
    saved(tap_jar(), 'dress/fo-tap-jar.png')
