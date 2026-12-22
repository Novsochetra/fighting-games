"""Where the Dry Forest's tunnel opens on the camp: the broken end of its back wall, its boulders standing out one past
the other with a root down over them, so the wall ends in stone and not in a crack of sky.

    dress/fo-jamb.png   laid `'behind'`, its foot on the tunnel's floor, its head in the deck over it

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_jamb.py
"""
import numpy as np

from sp_zone_forest_boughs import limb
from sp_zone_forest_ink import TEAL, blade, canvas, chances, outlined, put, saved
from sp_zone_forest_stones import LATERITE, SANDSTONE, stone

WIDTH, HEIGHT = 32, 60
# (left, top, width, height, of laterite), each one's right end somewhere else
STONES = [
    (2, 49, 14, 11, False), (17, 50, 12, 10, True), (6, 38, 22, 11, True), (0, 26, 13, 12, True),
    (14, 27, 12, 10, False), (3, 14, 17, 12, True), (21, 15, 6, 11, False), (6, 1, 12, 12, False), (19, 4, 10, 10, True),
]
ROOT = [(20, 0, 1.6), (17, 11, 1.5), (21, 22, 1.4), (18, 33, 1.1), (22, 44, 0.7)]
# it stands in the tunnel's shade, the day of the camp on its outer edge
SHADE, KEPT = np.array([48, 50, 46], float), (0.42, 0.72)


def jamb():
    chance = chances(19)
    array = canvas(WIDTH, HEIGHT)
    for left, top, width, height, red in STONES:
        for x in range(left, left + width):
            for y in range(top + 1, min(HEIGHT, top + height + 2)):
                put(array, x, y, TEAL[5])

        stone(array, (left, top), (width, height), chance, LATERITE if red else SANDSTONE)

    limb(array, ROOT, 3)
    for x, y in ((25, 14), (24, 49), (20, 37), (27, 49), (25, 26)):
        blade(array, x, y, chance.randint(3, 6), chance)

    outlined(array, TEAL[5], sides=((1, 0), (0, 1)))
    solid = array[..., 3] > 0
    kept = np.linspace(*KEPT, WIDTH)[None, :, None]
    toned = array[..., :3] * kept + SHADE * (1 - kept)
    array[solid, :3] = np.rint(toned[solid]).astype(np.uint8)

    return array


if __name__ == '__main__':
    saved(jamb(), 'dress/fo-jamb.png')
