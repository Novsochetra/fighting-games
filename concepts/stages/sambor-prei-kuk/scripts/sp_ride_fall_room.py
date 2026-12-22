"""One of the raiders' lamplit drifts the fall passes (sp_ride_fall.py), where the diggers keep their tools: the
same timbers and lamp as their others, a water pot and two hoes where those have heaps of spoil.
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_layers_east_gallery import drift

DRESS = art.GAME / 'backdrops/sambor-prei-kuk/dress'
# the lamp's own colour on what stands beside it
WARM = np.array((1.0, 0.68, 0.46))
# where the two heaps are, from the drift's middle and its foot: (left, right), and how high they are
HEAPS, HIGH = ((-19, -4), (3, 19)), 12
FLOOR = 10


def beside_lamp(name, box):
    values = np.asarray(Image.open(DRESS / f'{name}.png').convert('RGBA').crop(box)).astype(float)
    values[..., :3] *= WARM

    return Image.fromarray(np.rint(values).astype(np.uint8), 'RGBA')


def tool_drift(width, height):
    values = np.asarray(drift(width, height).convert('RGBA')).copy()
    middle, floor = width // 2, height - FLOOR
    for left, right in HEAPS:
        rows = slice(floor - HIGH, floor)
        values[rows, middle + left:middle + right] = values[floor - 2 * HIGH:floor - HIGH, middle + left:middle + right][::-1]

    out = Image.fromarray(values, 'RGBA')
    out.alpha_composite(beside_lamp('mo-pot', (3, 0, 18, 15)), (middle - 20, floor - 14))
    out.alpha_composite(beside_lamp('di-hoes', (0, 0, 28, 25)), (middle + 4, floor - 24))

    return out
