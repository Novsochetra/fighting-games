"""The old arcade's tree, freed of its painted cloth."""
import numpy as np
from PIL import Image



def bare_trunk(tree):
    """The krama tree without its painted cloth: the trunk runs on where it was."""
    pixels = np.asarray(tree).copy()
    red = (pixels[..., 0].astype(int) > pixels[..., 1].astype(int) + 60) & (pixels[..., 0] > 130)
    rows = np.flatnonzero(red[60:].any(1)) + 60
    for row in range(rows.min(), rows.max() + 1):
        pixels[row, 34:43] = pixels[86 + row % 3, 34:43]

    return Image.fromarray(pixels)
