"""The far bank of the Dry Forest's gully, its crest laid stone by stone over the plain back wall there, whose
top was one ruled line: boulders at four heights, a low place between them with a root coming over it, ferns,
and turf lying on every ledge. Cooler and a good step dimmer than the ground in front, its dark lines pale with the
air between, so the gully reads as a gap and not as one more step of the near bank.

    dress/fo-bank.png   128 wide, laid `'behind'` at the gully's middle; its row 24 is the wall's top

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_bank.py
"""
import numpy as np

from sp_zone_forest_boughs import limb
from sp_zone_forest_ink import GRASS, TEAL, blade, canvas, chances, outlined, put, saved
from sp_zone_forest_leaves import COOL, SUNNY, hand, toned
from sp_zone_forest_stones import LATERITE, SANDSTONE, stone

WIDTH, HEIGHT = 128, 46
# (left, top, width, height, of laterite), the lowest course first so each lies on the one under it
STONES = [
    (0, 30, 17, 13, True), (18, 32, 22, 12, False), (41, 31, 14, 13, True), (56, 33, 20, 11, True),
    (77, 31, 15, 13, False), (93, 32, 19, 12, True), (113, 30, 15, 13, False),
    (0, 17, 24, 13, False), (25, 20, 14, 12, True), (40, 25, 13, 7, False), (55, 28, 11, 6, True),
    (67, 21, 21, 11, True), (89, 24, 10, 8, False), (100, 18, 13, 13, True), (113, 15, 15, 15, True),
    (4, 7, 17, 10, True), (72, 14, 13, 7, False), (106, 8, 14, 10, False),
]
# what the ground there is seen through: cool shade, and a little of the wood's pale air
SHADE, KEPT = np.array([66, 86, 88], float), 0.5
# roots let down over the low place, each crooked in its own way and none across another: (x, y, half its thickness)
ROOTS = [
    [(67, 18, 2.0), (64, 23, 2.0), (68, 30, 1.7), (65, 37, 1.4), (68, 45, 0.8)],
    [(49, 25, 1.5), (45, 30, 1.4), (48, 36, 1.1), (44, 45, 0.6)],
    [(72, 19, 1.2), (77, 24, 1.0), (75, 31, 0.8), (79, 38, 0.5)],
]
# they lie nearer than the stones, and keep more of their own brown
ROOT_KEPT, SUN = 0.86, 1.3
ROOT_EDGE = (62, 64, 56)


def crest(array):
    return [int(rows[0]) if (rows := np.nonzero(array[:, x, 3])[0]).size else None for x in range(array.shape[1])]


def turfed(array, chance):
    """turf on every ledge: a lit row, two of straw, and roots of it hanging down the stone"""
    tops = crest(array)
    for x, top in enumerate(tops):
        if top is None:
            continue

        put(array, x, top - 1, GRASS[1] if x % 7 else GRASS[0])
        put(array, x, top, GRASS[2])
        for i in range(1, chance.choice([1, 2, 2, 3, 4])):
            put(array, x, top + i, GRASS[4] if i % 2 else GRASS[3])

        if chance.random() < 0.3:
            blade(array, x, top - 2, chance.randint(1, 4), chance)


def hazed(array, kept):
    solid = array[..., 3] > 0
    array[solid, :3] = np.rint(array[solid, :3] * kept + SHADE * (1 - kept)).astype(np.uint8)


def bank():
    chance = chances(77)
    array = canvas(WIDTH, HEIGHT)
    for x in range(WIDTH):
        for y in range(29, 40):
            put(array, x, y, TEAL[5])

    for left, top, width, height, red in STONES:
        for x in range(left, left + width):
            for y in range(top + 2, min(HEIGHT - 3, top + height + 2)):
                put(array, x, y, TEAL[5])

        stone(array, (left, top), (width, height), chance, LATERITE if red else SANDSTONE)

    outlined(array, TEAL[5], sides=((1, 0), (0, 1), (-1, 0)))
    turfed(array, chance)
    for x, y, tone, ramp in ((30, 18, 4, SUNNY), (26, 19, 3, SUNNY), (95, 21, 4, SUNNY), (92, 23, 3, COOL), (99, 20, 3, COOL)):
        hand(array, (x, y), toned(ramp, tone), chance, down=-np.pi / 2, long=8, spread=2.6)

    root = canvas(WIDTH, HEIGHT)
    for seed, points in enumerate(ROOTS):
        limb(root, points, seed)

    hazed(array, KEPT)
    solid = root[..., 3] > 0
    edge = solid & (root[..., :3].sum(axis=-1) < 100)
    root[solid, :3] = np.clip(root[solid, :3] * SUN, 0, 255).astype(np.uint8)
    root[edge, :3] = ROOT_EDGE
    hazed(root, ROOT_KEPT)
    array[solid] = root[solid]

    return array


if __name__ == '__main__':
    saved(bank(), 'dress/fo-bank.png')
