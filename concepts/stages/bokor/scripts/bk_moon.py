"""The moon's rim on the Roof Terrace (round-1 review, Roof lighting): the moon hangs to the left over
the sea, so every stack, the water tank and the beacon house catch a pale line down their left
edges, one colour, laid on the outermost opaque pixel(s) of each row.
"""
import numpy as np
from PIL import Image

MOON = (188, 202, 198)


def moon_rimmed(image, width=1, colour=MOON):
    values = np.asarray(image.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    for y in range(values.shape[0]):
        columns = np.nonzero(solid[y])[0]
        if columns.size:
            left = columns[0]
            values[y, left:left + width, :3] = colour

    return Image.fromarray(values, 'RGBA')


GLASS_DARK = (47, 76, 85)
GLASS_SHEEN = (66, 100, 108)


def dark_glass(image, box=(3, 8, 16, 18)):
    # a roof lamp before it is lit, so nothing glows until the lamp catches
    values = np.asarray(image.convert('RGBA')).copy()
    left, top, right, bottom = box
    glass = values[top:bottom, left:right]
    brightness = glass[..., :3].astype(int).sum(axis=2)
    glass[brightness > 520, :3] = GLASS_SHEEN
    glass[(brightness > 380) & (brightness <= 520), :3] = GLASS_DARK

    return Image.fromarray(values, 'RGBA')
