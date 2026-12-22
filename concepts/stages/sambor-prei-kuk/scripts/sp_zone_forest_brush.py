"""Two dark bushes that stand behind the spirit house's rows of candles, so the mission's first flames burn against
leaf shade and not against the brightest of the haze: small hands of leaves, the sun on their upper left.

    dress/fo-bush-a.png, -b.png   their foot 3 rows under the walk line

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_brush.py
"""
import numpy as np

from sp_zone_forest_ink import canvas, chances, put, saved, shadow_under
from sp_zone_forest_leaves import COOL, SUNNY, hand, toned

# (width, height, its crowns as (middle, half width, how tall))
BUSHES = {
    'a': (56, 40, [(16, 15, 27), (32, 14, 33), (44, 11, 21)]),
    'b': (50, 34, [(13, 12, 22), (27, 13, 27), (39, 10, 17)]),
}


def crest(crowns, x):
    return max(tall * max(0, 1 - (abs(x - at) / half) ** 2.6) ** 0.6 for at, half, tall in crowns)


def bush(width, height, crowns, seed):
    chance = chances(seed)
    array = canvas(width, height)
    foot = height - 3
    for x in range(2, width - 2):
        for y in range(round(foot - crest(crowns, x) + 4), foot):
            put(array, x, y, COOL[0] if (x + y) % 5 else COOL[1])

    # stems between the leaves, low down
    for x in range(9, width - 8, 7):
        for y in range(foot - 8, foot):
            put(array, x + (foot - y) // 4, y, '43402a')

    for y in np.arange(foot - 2, 2, -3.6):
        for x in np.arange(5 + chance.uniform(0, 4), width - 4, 5.6):
            up = (foot - y) / max(1, crest(crowns, x))
            if up > 0.94:
                continue

            at, half, tall = max(crowns, key=lambda one: one[2] * (1 - abs(x - one[0]) / one[1]))
            # a hand points out from the heart of its crown
            out = np.arctan2(y - (foot - tall * 0.3), x - at)
            sun = up * 1.6 - (x - at) / half * 1.2 + chance.uniform(-0.9, 0.9)
            ramp = COOL if sun < 0.7 else SUNNY
            hand(array, (x + chance.uniform(-1, 1), y), toned(ramp, round(1.2 + sun)), chance, down=out, long=chance.uniform(3.8, 5.4), spread=2.8)

    shadow_under(array, 3)

    return array


if __name__ == '__main__':
    for number, (name, (width, height, crowns)) in enumerate(BUSHES.items()):
        saved(bush(width, height, crowns, 120 + number), f'dress/fo-bush-{name}.png')
