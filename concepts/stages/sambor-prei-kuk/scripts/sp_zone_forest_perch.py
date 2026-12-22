"""The bee-eater's perch at the raiders' tunnel: a dead sapling snapped off short, one dry limb going out from it
under the bird's own twig.

    dress/fo-snag.png   its foot 2 under the walk line, the limb 14 over it

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_perch.py
"""
from sp_zone_forest_boughs import BARK, limb
from sp_zone_forest_ink import GRASS, blade, canvas, chances, put, saved


def snag(width=38, height=36):
    chance = chances(17)
    array = canvas(width, height)
    limb(array, [(25, 23, 1.7), (15, 21, 1.3), (6, 21, 1.1), (1, 18, 0.7)], 2)
    limb(array, [(10, 21, 0.8), (7, 25, 0.6), (3, 26, 0.5)], 3)
    limb(array, [(24, 35, 3.9), (25, 27, 2.9), (24, 18, 2.6), (27, 8, 2.1)], 5)
    limb(array, [(25, 17, 1.4), (31, 11, 1.0), (33, 5, 0.6)], 1)
    # its top broken into two points
    for x, y, tone in ((26, 6, 5), (26, 5, 6), (28, 5, 3), (28, 4, 4), (28, 3, 5), (25, 7, 6), (29, 6, 1)):
        put(array, x, y, BARK[tone])

    for x in (18, 20, 22, 28, 30, 31):
        blade(array, x, 34, chance.randint(3, 7), chance)

    for x in range(17, 33):
        put(array, x, 35, GRASS[4] if x % 3 else GRASS[3])

    return array


if __name__ == '__main__':
    saved(snag(), 'dress/fo-snag.png')
