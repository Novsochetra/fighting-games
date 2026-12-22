"""`decks/pdTrestle32`: the two planks the big jar stands on, laid out from the camp's lip over one sawhorse,
seen flat from the side. Its walk line is its first row, its last two rows stand in the yard's gravel."""
import numpy as np

from pd_dress_hill_tone import BARK, WOOD
from pd_hill_kit import picture_of
from pd_zone_cut_scaffold import board
from pd_zone_cut_wood import DARK, lashing, pole

WIDE, TALL = 34, 33
HEAD = 9
# from this column on the planks lie on the camp's own ground
LIP = 17


def legs(pixels):
    """The far pair in the shade first, the near pair splayed over it, under the deck's free end alone."""
    pole(pixels, (12, TALL - 2), (9, HEAD), (4, 3), BARK, 3, 1.9)
    pole(pixels, (10, TALL - 7), (17, HEAD), (3, 3), BARK, 8, 1.2)
    pole(pixels, (3, TALL), (7, HEAD - 1), (5, 4), WOOD, 11, 0.3)


def sawhorse():
    pixels = np.zeros((TALL, WIDE, 4))
    legs(pixels)
    pole(pixels, (3, 7), (15, 7), (5, 5), WOOD, 21, 0.7)
    lashing(pixels, 4, 11, 6, 1)
    pixels[:, LIP:] = 0
    board(pixels, 0, 19, 0, 7)
    board(pixels, 19, WIDE, 0, 8)
    pixels[5, 1:LIP] = (*DARK, 255)

    return picture_of(pixels)


def horses():
    return {'pdTrestle32': sawhorse()}
