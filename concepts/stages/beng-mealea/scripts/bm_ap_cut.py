"""Her head as ChatGPT painted it, on the picture's own pixels (each is 4 x 4 of the file's) and in
her inks: the face, and the cap of hair over it. The hair below the cap is drawn new (bm_ap_lock).
"""
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from bm_ap_inks import CLEAR, FACE_INKS, HAIR_INKS, LIGHT

PICTURE = Path(__file__).resolve().parents[1] / 'chatgpt/ap-moves.png'
PIXEL = 4

# from which light on a painted pixel is which ink
IN_HAIR = [(0, HAIR_INKS[0]), (26, HAIR_INKS[1]), (43, HAIR_INKS[2]), (60, HAIR_INKS[3]), (72, HAIR_INKS[4]), (106, HAIR_INKS[5]), (145, HAIR_INKS[6])]
IN_FACE = [(0, HAIR_INKS[0]), (24, HAIR_INKS[1]), (45, HAIR_INKS[3]), (72, FACE_INKS[0]), (112, FACE_INKS[1]), (146, FACE_INKS[2]), (190, FACE_INKS[3]), (222, FACE_INKS[4])]


@lru_cache
def native():
    """The picture on its own pixels, and which of them are the magenta."""
    pixels = np.asarray(Image.open(PICTURE).convert('RGB'))
    high, wide = pixels.shape[0] // PIXEL, pixels.shape[1] // PIXEL
    blocks = pixels.reshape(high, PIXEL, wide, PIXEL, 3).swapaxes(1, 2).reshape(high, wide, -1, 3)
    picture = np.median(blocks, axis=2).astype(int)
    red, green, blue = np.moveaxis(picture, -1, 0)

    return picture, (red > green + 60) & (blue > green + 45)


def inked(light, table):
    starts, inks = zip(*table)

    return np.array(inks)[np.searchsorted(starts, light, side='right') - 1]


def inside(shape, outline):
    """The pixels a polygon of pixel middles holds, its own edge too."""
    mask = Image.new('1', shape[::-1])
    ImageDraw.Draw(mask).polygon(outline, fill=1, outline=1)

    return np.asarray(mask)


def cut(cap, face):
    """The cap and the face of one pose on the whole picture's grid."""
    picture, magenta = native()
    light = picture @ LIGHT
    hair = np.where(magenta, CLEAR, inked(light, IN_HAIR))
    skin = inked(light, IN_FACE)
    on_face = inside(magenta.shape, face) & ~magenta
    out = np.where(inside(magenta.shape, cap), hair, CLEAR)

    return np.where(on_face, skin, out)
