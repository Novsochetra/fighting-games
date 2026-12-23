"""The great silk-cotton tree's trunk, out of the second forest painting at pixels fine enough for a tree this
big: turned about, so its light falls from the left, and cut along its own edges."""
import numpy as np
from PIL import Image

from bm_art import snapped
from bm_scene_field_tones import lightness, stretched

ACROSS = 713
# the tree in the painting turned about, its first and last column
TREE = (101, 278)
FOOT = 276
# its sides as (row, column) of that part, down to where the litter lies on its roots
LEFT = [(0, 65), (40, 64), (60, 63), (100, 62), (115, 61), (130, 59), (150, 56), (175, 54), (195, 53), (210, 52),
        (220, 50), (228, 48), (238, 44), (248, 36), (256, 28), (262, 23), (270, 18), (276, 16)]
RIGHT = [(0, 97), (30, 98), (50, 100), (80, 102), (100, 104), (120, 105), (160, 105), (190, 105), (205, 107),
         (215, 110), (225, 114), (238, 122), (248, 130), (255, 142), (262, 152), (270, 158), (276, 160)]
# a squared stone the painter set between its roots, and the bough he had leave it: bark lies there instead
STONE = (77, 104, 253, 276)


def trunk():
    """Its light, 0 to 1, 177 by 277, its foot on the last row; NaN is air."""
    whole = snapped('field-near-r2', width=ACROSS, keyed=False).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    pixels = np.asarray(whole.convert('RGB').crop((TREE[0], 0, TREE[1], FOOT + 1))).astype(float)
    rows = np.arange(len(pixels))
    column = np.arange(pixels.shape[1])[None]
    left, right = (np.interp(rows, *zip(*side)).round()[:, None] for side in (LEFT, RIGHT))
    light = stretched(lightness(pixels), 34, 226)
    light = np.where((column >= left) & (column <= right), light, np.nan)
    first, last, top, foot = STONE
    # the folds over it go on down to the ground, the deeper the darker
    down = np.arange(foot + 1 - top)
    light[top:foot + 1, first:last] = light[top - 1 - down % 5, first:last] * (0.92 - down * 0.014)[:, None]

    return light
