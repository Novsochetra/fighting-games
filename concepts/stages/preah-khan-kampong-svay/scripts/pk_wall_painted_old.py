"""The pictures of the Outer Wall from before it was painted, as their first makers left them in `build/rework/old/`, for the few
places that still stand on one of them, and saving what is made of one."""
from pathlib import Path

import numpy as np
from PIL import Image

from pk_sheet import OUT
from pk_wall_painted_save import written

OLD = Path(__file__).resolve().parent.parent / 'build' / 'rework' / 'old'


def saved(name, art, line):
    written(Image.fromarray(art.astype(np.uint8)), OUT / 'wall' / f'{name}.png')
    print(name, art.shape[1], 'x', art.shape[0], line)


def old(name):
    return np.array(Image.open(OLD / f'{name}.png').convert('RGBA'))
