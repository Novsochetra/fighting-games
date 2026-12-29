"""The dark back of the crystal passage and of the old drift under the camp: where it lies, with a
ragged gap that lets the far cave through (pb_deep_teeth.py paints it)."""
import numpy as np

from pb_zone_deep_lay import inside
from pb_zone_deep_map import LEFT, RIGHT, TALL

WIDE = RIGHT - LEFT
# corners from the zone's wall and rows of the screen
WALL = [(676, 0), (682, 52), (700, 78), (694, 104), (712, 128), (706, 216), (884, 216), (876, 168), (858, 150),
        (872, 120), (850, 92), (862, 58), (880, 0)]
GAPS = [[(812, 92), (820, 76), (832, 70), (842, 84), (846, 108), (838, 126), (824, 130), (814, 112)]]


def shape(corners):
    """The drawn shape, its edge ragged by a few pixels either way."""
    rows, columns = np.mgrid[0:TALL, 0:WIDE]
    whole = inside((TALL, WIDE), [(x - LEFT, y) for x, y in corners])
    aside = np.round(4 * np.sin(rows / 5.3) + 3 * np.sin(rows / 2.1 + 1)).astype(int)
    down = np.round(3 * np.sin(columns / 4.7) + 2 * np.sin(columns / 1.9)).astype(int)

    return whole[np.clip(rows + down, 0, TALL - 1), np.clip(columns + aside, 0, WIDE - 1)]
