"""The Conduit's own animals, into dress/cz-*: the frog in the sump's light and the turtle on its log, out of
np-life-small as they were painted.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from np_art import painting, pieces
from np_zone_conduit_cells import few
from np_zone_conduit_tone import toned

SHEET = Path.home() / 'ComfyUI-Shared/output/neak-pean/np-life-small_00001_.png'
# the sheet's width for each animal's own size on the road, and its place among the sheet's pieces
ANIMALS = {'cz-frog-0': (112, 0, 0.7), 'cz-frog-1': (112, 2, 0.7), 'cz-turtle': (150, 6, 0.6)}
COLOURS = 24


def animal(wide, number, light):
    whole = pieces(painting(str(SHEET), wide, 256))[number]

    return toned(few(np.asarray(whole.crop(whole.getbbox())), COLOURS), light)


def build():
    return {name: Image.fromarray(animal(*look)) for name, look in ANIMALS.items()}
