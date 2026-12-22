"""The hanging branch of the terraces' painting, and the shade everything nearer than the road stands in there."""
import numpy as np
from PIL import Image

from pd_art import trimmed
from pd_hill_pieces import piece


def frangipani_branch(width=430):
    """The hanging branch without the second stem the painting's side cuts off."""
    pixels = np.asarray(piece('branch', width)).copy()
    y, x = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    stem = 1.35 * width / 430
    pixels[(x < 26 * stem) & (y > x * 0.78 + 7 * stem)] = 0

    return trimmed(Image.fromarray(pixels))


SHADOW = ((24, 34, 32), (34, 48, 42), (48, 64, 50), (70, 86, 60), (112, 118, 78))
