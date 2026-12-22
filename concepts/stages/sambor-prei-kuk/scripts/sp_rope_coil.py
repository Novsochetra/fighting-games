"""A coil of rope hung up by its neck, for the Dig's second trestle and the hoist's opening (sp_zone_dig_trestle.py,
sp_ride_hollow.py): turns of it one in the other with a hard dark edge to each, lit on their upper left, open in the
middle and bound twice at the top.
"""
import numpy as np
from scipy import ndimage


def coil(wide, tall, tones, edge, turns=2):
    """`tones` from the light to the shade. Its picture is a pixel wider than `wide` by `tall` all round."""
    height, width = tall + 2, wide + 2
    ys, xs = np.mgrid[:height, :width].astype(float)
    across, down = xs - (width - 1) / 2, ys - (height - 1) / 2
    values = np.zeros((height, width, 4), np.uint8)

    def inside(less):
        return (across / (wide / 2 - less)) ** 2 + (down / (tall / 2 - less)) ** 2 <= 1

    lit = -(across / wide + down / tall)
    tone = np.where(lit > 0.12, 0, np.where(lit > -0.22, 1, 2))
    # the lay of the rope: a darker notch across it every few pixels, aslant
    round_it = np.arctan2(down * wide / tall, across) * (wide + tall) / 4
    for turn in range(turns):
        ring = inside(turn * 3) & ~inside(turn * 3 + 2)
        values[ndimage.binary_dilation(ring) & (values[..., 3] == 0)] = (*edge, 255)
        notch = np.floor(round_it + turn * 2 + inside(turn * 3 + 1)) % 4 == 0
        for step in range(3):
            values[ring & (np.minimum(tone + notch, 2) == step)] = (*tones[step], 255)

    middle = width // 2
    for row in (2, 4):
        values[row, middle - 2:middle + 3] = (*tones[0], 255)
        values[row + 1, middle - 2:middle + 3] = (*tones[2], 255)

    return values
