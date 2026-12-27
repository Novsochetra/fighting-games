"""`krutPerchShade` (assets/sprites/fx, a pixel to a world pixel), the dark Krut's talons press on the rim of a stone he stands on.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_krut_perch.py
"""
import numpy as np

from pk_fx_lib import inks, picture
from pk_strip import strip

SHADE = inks('33241f')[0]
# two talons side by side, darker in the middle of each
TALONS = ('.xxxxxxxxxx..xxxxxxxxxxx.', '..xxxxxxxx....xxxxxxxxx..', '....xxxx........xxxxx....')


def shade():
    cell = np.array([[mark == 'x' for mark in row] for row in TALONS])

    return picture(np.where(cell[..., None], SHADE, 0), cell * 255)


if __name__ == '__main__':
    strip('krutPerchShade', [shade()])
