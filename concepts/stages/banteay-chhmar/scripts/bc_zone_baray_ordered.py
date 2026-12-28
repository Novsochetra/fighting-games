"""The Dry Baray's things out of the pictures ordered from ChatGPT: the leaning tamarind and the village dog."""
import numpy as np
from PIL import Image

from bc_dress_morning_tools import finished, ordered, stack
from bc_zone_baray_decks import shrink
from bc_zone_baray_stone import moving


def without_pink(piece):
    """What is left of the key's colour on a leaf's edge takes the leaf's green."""
    values = np.asarray(piece).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    values[(red > green + 12) & (blue > green - 14) & (red > 150) & (values[..., 3] > 0)] = (110, 122, 52, 255)

    return Image.fromarray(values, 'RGBA')


def tamarind():
    return finished(without_pink(shrink('tamarind', (24, 0, 1234, 864), width=168)))


def dog():
    """Asleep, one ear up, awake, looking about: one foot line for all four."""
    poses = ((18, 180, 430, 362), (460, 130, 872, 362), (902, 100, 1300, 362), (1345, 56, 1745, 362))
    heads = [ordered('village-dog', box, height) for box, height in zip(poses, (10, 14, 16, 18))]
    wide = max(piece.width for piece in heads)

    return moving([np.asarray(stack(wide, 18, [(piece, 0, 18 - piece.height)])) for piece in heads], 14)


def pieces():
    return {'bz-tamarind': [tamarind()], 'bz-dog': dog()}
