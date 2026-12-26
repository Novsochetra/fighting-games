"""A clump of pale mushrooms by the Cave's cell, where no day comes for anything green."""
import numpy as np

from pd_hill_kit import picture_of
from pd_kit_matter import ramp

CAP = ramp('#3a2c2a', '#64493c', '#8f6e56', '#b8977a', '#dcc7a4')
STEM = ramp('#4c4440', '#857a70', '#b5aa9a')

# each mushroom: (its middle, how tall, half its cap, how deep the cap)
CLUMP = [(6, 8, 3.6, 4), (21, 7, 3.4, 4), (13.5, 13, 5.6, 5), (26, 4, 2.4, 3), (2, 4, 2.0, 2), (17.5, 5, 2.4, 3)]


def mushrooms():
    """Shelves of them on thin stems, each cap lit on its left, its gills in shade."""
    pixels = np.zeros((18, 29, 4))
    foot = len(pixels) - 2
    for middle, tall, half, deep in CLUMP:
        for up in range(tall):
            column = int(middle + (0.6 if up > tall * 0.5 else 0))
            for step in range(1 + (tall > 6)):
                pixels[foot - up, column + step] = (*STEM[2 - step - (up > tall - deep - 2)], 255)
        for row in range(deep):
            wide = half * (1 - ((deep - 0.35 - row) / deep) ** 2) ** 0.62
            for column in range(int(np.ceil(middle - wide)), int(np.floor(middle + wide)) + 1):
                across = (column - middle) / half
                tone = 3.6 - across * 1.5 - (row / deep) * 0.8 + (row == 0) * 0.6
                pixels[foot - tall - deep + 2 + row, column] = (*CAP[int(np.clip(round(tone), 1, 4))], 255)
        under = foot - tall + 2
        for column in range(int(np.ceil(middle - half * 0.8)), int(np.floor(middle + half * 0.8)) + 1):
            pixels[under, column] = (*CAP[0 if column % 2 else 1], 255)
    # the wet they grow out of
    pixels[foot + 1, 1:28] = (32, 27, 29, 120)

    return picture_of(pixels)
