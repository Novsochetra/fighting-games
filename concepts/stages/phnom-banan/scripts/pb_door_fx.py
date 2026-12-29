"""The light on the gate tower once the boss has yielded, a world pixel a picture pixel: the flame
on its standing lamp, the warm round it lays on the stone, and the doorway's own brightening, four
frames each, into assets/backdrops/phnom-banan/fx/.

    ~/flux3-env/bin/python pb_door_fx.py
"""
import numpy as np
from PIL import Image

from pb_art import save

# a flame's frames: digits are FLAME's shades, its foot on the last row
FLAMES = [
    ['  1  ', '  1  ', ' 121 ', ' 121 ', '12321', '12321', ' 232 ', '  2  '],
    ['     ', ' 1   ', ' 11  ', ' 121 ', ' 1221', '12321', ' 232 ', '  2  '],
    ['  1  ', ' 11  ', ' 121 ', '1221 ', '12321', '12321', ' 232 ', '  2  '],
    ['     ', '   1 ', '  11 ', ' 121 ', '12221', '12321', ' 232 ', '  2  '],
]
FLAME = {'1': (214, 92, 30, 255), '2': (255, 176, 54, 255), '3': (255, 244, 188, 255)}
# [share of the halo's reach, alpha], widest first
RINGS = [(1.0, 22), (0.7, 36), (0.42, 52), (0.2, 70)]
WARM = (255, 168, 72)
REACH = [21, 20, 22, 20]
# the doorway's opening in world pixels, and how strong its light is in each frame
DOORWAY = (8, 37)
GLOW = [58, 50, 66, 52]


def flame(rows):
    values = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, mark in enumerate(row):
            if mark != ' ':
                values[y, x] = FLAME[mark]

    return Image.fromarray(values)


def halo(reach):
    """Hard rings of warm light, their edges broken every other pixel so that none reads as a disc."""
    size = 2 * max(REACH) + 1
    middle = size // 2
    rows, columns = np.mgrid[0:size, 0:size]
    apart = np.hypot(columns - middle, (rows - middle) * 1.2) + (rows + columns) % 2 * 1.4
    values = np.zeros((size, size, 4), np.uint8)
    for share, alpha in RINGS:
        values[apart <= reach * share] = (*WARM, alpha)

    return Image.fromarray(values)


def doorway(strength):
    """Brightest where the lamp stands far inside, low in the opening, gone under the lintel."""
    width, height = DOORWAY
    rows, columns = np.mgrid[0:height, 0:width]
    share = np.clip(1.2 - np.hypot((columns - (width - 1) / 2) / 6, (rows - height + 9) / 24), 0, 1)
    steps = np.minimum((share * 4 + (rows + columns) % 2 * 0.5).astype(int), 4)
    values = np.zeros((height, width, 4), np.uint8)
    values[..., :3] = WARM
    values[..., 3] = steps * strength // 4
    values[values[..., 3] == 0] = 0

    return Image.fromarray(values)


if __name__ == '__main__':
    for frame in range(4):
        save(flame(FLAMES[frame]), f'fx/door-flame-{frame}.png')
        save(halo(REACH[frame]), f'fx/door-halo-{frame}.png')
        save(doorway(GLOW[frame]), f'fx/door-glow-{frame}.png')
