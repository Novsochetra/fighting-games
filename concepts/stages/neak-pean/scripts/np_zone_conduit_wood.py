"""The raiders' timber in the Conduit, cut from ChatGPT's paintings: the shelf in the first vault (the
first stall of stages), the boardwalk over the cistern (boardwalk) and the props under the broken vault
(the frame of np-drain-near). `walk` is row 0 of both decks.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from np_art import painting
from np_settle import settled
from np_zone_conduit_cells import art, few, without_crumbs
from np_zone_conduit_tone import toned
from np_zone_conduit_vault import untinted

PAINTING_WIDE, COLOURS = 543, 32
NEAR = Path.home() / 'ComfyUI-Shared/output/neak-pean/np-drain-near_00001_.png'
# how much light their places have
SHELF_LIGHT, WALK_LIGHT, PROPS_LIGHT = 0.56, 0.5, 0.52
# the water the boardwalk's left posts stand in, and how much of its colour lies over them
WATER_ROW, WET, WATER = 56, 0.45, np.array((20, 84, 88), float)


def without(pixels, *gone, axis=1):
    """The picture less these spans of columns (or rows), taken out where a pole runs on alike."""
    keep = np.ones(pixels.shape[axis], bool)
    for first, last in gone:
        keep[first:last] = False

    return np.compress(keep, pixels, axis)


def longer(pixels, first, last, more):
    """`more` rows more: the painted length from `first` to `last` once again, as often as it takes."""
    again = np.resize(np.arange(first, last), more)

    return np.concatenate([pixels[:last], pixels[again], pixels[last:]])


def shelf():
    """Its posts end at the deck, whose poles are cut where nothing is tied to them."""
    stall = art('stages', PAINTING_WIDE, COLOURS)[102:148, 25:96]
    stall = without(stall, (3, 6), (64, 68))

    return toned(untinted(longer(stall, 38, 40, 2)), SHELF_LIGHT)


def walk():
    """The whole walk of the three; its two left posts go on down into the cistern."""
    whole = art('boardwalk', PAINTING_WIDE, COLOURS)[71:119, 11:169]
    whole = np.insert(whole, [30, 80], whole[:, [30, 80]], axis=1)
    deep = np.zeros((64, *whole.shape[1:]), np.uint8)
    deep[:48] = whole
    left = slice(0, 60)
    deep[:, left] = longer(whole[:, left], 28, 40, 16)
    out = toned(untinted(deep), WALK_LIGHT)
    solid = out[WATER_ROW:, left, 3] > 0
    out[WATER_ROW:, left, :3][solid] = (out[WATER_ROW:, left, :3][solid] * (1 - WET) + WATER * WET).astype(np.uint8)

    return out


def props():
    """The painted frame without the grass at its feet, 57 rows from the vault's lowest stones down."""
    whole = few(np.asarray(painting(str(NEAR), None, 256)), COLOURS)
    left, top, right, foot = 39, 25, 78, 82

    return toned(without_crumbs(whole[top:foot, left:right]), PROPS_LIGHT)


def decks():
    return {'npDrainShelf64': settled(Image.fromarray(shelf())), 'npDrainWalk160': settled(Image.fromarray(walk()))}


def dress():
    return {'cz-timbers': settled(Image.fromarray(props()))}
