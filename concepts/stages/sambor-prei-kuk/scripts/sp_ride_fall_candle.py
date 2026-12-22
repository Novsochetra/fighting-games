"""The candle that still burns in one of the cuts the fall passes (`nailed`, sp_ride_fall_cuts.py), lit once the shaft has
its own shade and colours, or it would sink into both: rings of its light on the wall behind it, and on what stands near.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_ride_fall_cuts import CANDLE, by_the_candle

# what its light makes of a thing, from what is dark to what is pale; of the wall: a joint, a stone in shade, a stone,
# and each a step up nearer the flame
WARM = np.array([(50, 41, 40), (80, 55, 44), (114, 74, 50), (154, 100, 58), (200, 142, 82), (232, 186, 116)])
RINGS = [(25, 0), (16, 1), (8, 2)]
THINGS = [(16, (38, 74, 112, 200, 255)), (10, (30, 58, 88, 118, 190))]
BURNING = {(0, 1): (255, 246, 214), (0, 0): (255, 246, 214), (0, -1): (255, 206, 104), (0, -2): (255, 206, 104), (0, -3): (240, 134, 48),
           (-1, 0): (240, 134, 48), (1, 0): (255, 206, 104), (1, -1): (240, 134, 48)}
WAX = [(222, 190, 134), (178, 118, 66)]


def candlelit(image, at):
    """`at` is the left end and the top row of the cut"""
    values = np.asarray(image.convert('RGBA')).copy()
    masks = by_the_candle()
    cut = values[at[1]:at[1] + masks[0].shape[0], at[0]:at[0] + masks[0].shape[1]]
    x, y = CANDLE

    rows, columns = np.mgrid[:cut.shape[0], :cut.shape[1]]
    # no ring is drawn with a compass
    far = np.hypot(columns - x, (rows - y) * 0.86) + ndimage.gaussian_filter(np.random.default_rng(3).standard_normal(masks[0].shape), 1.4) * 5
    grey = cut[..., :3].mean(axis=2)
    tone = np.digitize(grey - ndimage.uniform_filter(grey, 7), (-3, 3))
    lit = [(masks[0] & (far < reach), np.minimum(tone + step, 4)) for reach, step in RINGS]
    lit += [(masks[1] & (far < reach), np.digitize(grey, steps)) for reach, steps in THINGS]
    for ring, tones in lit:
        cut[ring, :3] = WARM[tones][ring]

    for row in range(y + 2, y + 7):
        cut[row, x:x + 2, :3] = WAX

    for (across, down), colour in BURNING.items():
        cut[y + down, x + across, :3] = colour

    return Image.fromarray(values, 'RGBA')
