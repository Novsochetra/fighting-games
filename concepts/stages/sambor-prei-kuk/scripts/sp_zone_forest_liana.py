"""An old liana over the Dry Forest's gully: thin as a wrist, it comes down out of the crowns, sags and goes up again
farther along, and its shoots hang from it in leaf at unlike lengths, gold where the sun comes through them.

    dress/fo-liana.png   laid `'sky'`: its first row on the picture's top

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_liana.py
"""
import numpy as np

from sp_zone_forest_boughs import smoothed
from sp_zone_forest_ink import canvas, chances, put, saved
from sp_zone_forest_leaves import COOL, SUNNY, leaflet, toned

WIDTH, HEIGHT = 124, 126
SAG = [(10, -4, 1.2), (14, 22, 1.1), (24, 46, 1.2), (42, 62, 1.3), (62, 66, 1.3), (84, 54, 1.1), (103, 26, 1.0), (109, -4, 0.9)]
STEM = ['3f4440', '5c5038', '8a7044', 'b89a5e']
# the shoots, none where the weaver birds have hung their nests (sp_zone_forest_weavers.py): where along the sag each comes off it (a share of the whole), how long, how it leans
SHOOTS = [(0.24, 15, -0.1), (0.36, 30, 0.12), (0.45, 52, -0.05), (0.52, 24, 0.1), (0.83, 19, 0.08)]


def stem(array, path):
    for x, y, half in path:
        for dx in np.arange(-half, half + 0.1, 0.5):
            tone = 3 if dx < -half * 0.4 else 2 if dx < half * 0.4 else 1
            put(array, round(x + dx), round(y), STEM[tone])
            put(array, round(x + dx), round(y + half), STEM[max(0, tone - 2)])


def shoot(array, at, long, lean, chance):
    """leaves in pairs down a thread, smaller and farther apart to its end"""
    x, y = at
    due, side = chance.randint(1, 3), chance.choice([-1, 1])
    for i in range(long):
        put(array, round(x), round(y + i), STEM[1 if i % 3 else 2])
        x += lean + 0.3 * np.sin((i + at[0]) / 4.5)
        if i < due and i < long - 1:
            continue

        due += chance.randint(3, 4) + 2 * i // long
        side = -side
        light = 5 - 2 * i // long + chance.choice([0, 0, 1])
        leaflet(array, (x, y + i), side, toned(SUNNY if side < 0 or chance.random() < 0.4 else COOL, light))


def liana():
    chance = chances(61)
    array = canvas(WIDTH, HEIGHT)
    path = smoothed(SAG, 40)
    stem(array, path)
    for share, long, lean in SHOOTS:
        x, y, _ = path[int(share * (len(path) - 1))]
        shoot(array, (x, y + 1), long, lean, chance)

    # a leaf here and there on the climbing ends
    for share, side in ((0.08, -1), (0.14, 1), (0.19, -1), (0.88, 1), (0.93, -1)):
        x, y, _ = path[int(share * (len(path) - 1))]
        leaflet(array, (x, y), side, toned(SUNNY if side < 0 else COOL, 4))

    return array


if __name__ == '__main__':
    saved(liana(), 'dress/fo-liana.png')
