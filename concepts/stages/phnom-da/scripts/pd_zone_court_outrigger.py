"""The other end of the raiders' landing: planks on a mossy post at the screen's left edge, running in
off it to where the stage swings at rest, so there is a floor right to the edge of the fight."""
import numpy as np
from PIL import Image

from pd_zone_court_ink import lashing, level_pole, upright_pole
from pd_zone_court_props import board, wet_foot

# column 0 is the court's offset -20, row 0 the screen's row 152
WIDTH, HEIGHT = 34, 50
PLANKS = ((0, 9), (10, 21), (22, 33))
POST = 24


def outrigger():
    pixels = np.zeros((HEIGHT, WIDTH, 4), np.uint8)
    upright_pole(pixels, (POST - 1, HEIGHT - 1), (POST, 4), wide=5, seed=33)
    wet_foot(pixels, POST)
    level_pole(pixels, 0, WIDTH - 1, 5, thick=3, tones=(3, 2, 1))
    for i, (left, right) in enumerate(PLANKS):
        board(pixels, left, right, 0, seed=40 + i)
    lashing(pixels, POST, 6, 7, 5)

    return Image.fromarray(pixels)
