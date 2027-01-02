"""One thing cut out of a painting, toned, with the size it has in the game: a part for `pixelized`."""
import numpy as np
from PIL import Image

from ts_art import cleared, graded, raw_path, trimmed

# the boxes were measured on every fourth pixel
SPARE = 6


def cut(folder, name, box, scale, grade, mend=None):
    left, top, right, foot = box
    whole = cleared(Image.open(raw_path(f'{folder}/{name}')))
    whole = mend(whole) if mend else whole
    picture = trimmed(whole.crop((left - SPARE, top - SPARE, right + SPARE, foot + SPARE)))
    picture = graded(picture, **grade)

    return picture, tuple(round(side / scale) for side in picture.size)


def lighter_wall(whole, box, tones, by):
    """a back wall painted almost black, where a black hero would go under: its flat tones get lighter, its darker lines stay"""
    left, top, right, foot = box
    pixels = np.asarray(whole).copy()
    part = pixels[top:foot, left:right, :3].astype(int)
    brightest, dullest = part.max(-1), part.min(-1)
    wall = (brightest >= tones[0]) & (brightest <= tones[1]) & (brightest - dullest < 18)
    part[wall] += by
    pixels[top:foot, left:right, :3] = part

    return Image.fromarray(pixels)


# brightness before and after: dark boards get much more light, their joints a little, what is bright stays
IN_THE_DARK = ((0, 0), (22, 30), (40, 66), (66, 98), (110, 126), (160, 163), (255, 255))


def more_light_in(whole, box, tint=(1, 1, 1)):
    """a room painted so dark that a black hero goes under in it; every tone moves along one curve, so no speckle comes"""
    left, top, right, foot = box
    pixels = np.asarray(whole).copy()
    part = pixels[top:foot, left:right, :3].astype(float)
    brightest = part.max(-1, keepdims=True)
    after = np.interp(brightest, *zip(*IN_THE_DARK))
    lifted = ((after - brightest) / 32).clip(0, 1)
    light = after / np.maximum(brightest, 1) * (1 + lifted * (np.array(tint) - 1))
    pixels[top:foot, left:right, :3] = (part * light).round().clip(0, 255)

    return Image.fromarray(pixels)


# what glows orange: this red at least, and this much more red than green
HOT_RED, OVER_GREEN = 140, 58


def only_hot(whole, box):
    """only what is hot in one box: on the sheet of the grey plates its orange goes under, and the game lets it breathe"""
    pixels = np.asarray(whole).copy()
    red, green = pixels[..., 0].astype(int), pixels[..., 1].astype(int)
    hot = (red > HOT_RED) & (red - green > OVER_GREEN)
    left, top, right, foot = box
    inside = np.zeros_like(hot)
    inside[top:foot, left:right] = True
    pixels[~(hot & inside)] = 0

    return Image.fromarray(pixels)


# over this brightness only a part of what is more stays
MATTE, REST = 168, 0.2


def less_shine(whole, box, matte=MATTE):
    """a long white edge looks like plastic: in the box all that is brighter than matte stone comes down to it"""
    left, top, right, foot = box
    pixels = np.asarray(whole).copy()
    part = pixels[top:foot, left:right, :3].astype(float)
    brightest = part.max(-1, keepdims=True)
    after = np.where(brightest > matte, matte + (brightest - matte) * REST, brightest)
    pixels[top:foot, left:right, :3] = (part * after / np.maximum(brightest, 1)).round()

    return Image.fromarray(pixels)
