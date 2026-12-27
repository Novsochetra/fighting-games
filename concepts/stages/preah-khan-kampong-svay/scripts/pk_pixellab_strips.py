"""What PixelLab painted for this road (`pixellab/<thing>/`), frame by frame: cut out of its canvas, each pixel on the nearest of the scene's
colours, no speck left alone in the air, and packed side by side for the game. It paints nothing.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from pk_sheet import OUT, onto, picture_of
from pk_wall_painted_cut import solid
from pk_wall_painted_save import written
from pk_wall_painted_stones import parts

RAW = Path(__file__).parent.parent / 'pixellab'
SPRITES = OUT.parent.parent / 'sprites' / 'fx'


def inks(*names):
    return np.array([[int(name[at:at + 2], 16) for at in (1, 3, 5)] for name in names], float)


# the six browns all of this road's dust was painted in, dark to light
DUST = inks('#4b271b', '#704a34', '#926242', '#b07a52', '#ce9a6a', '#e6c08c')


def painted(name, box=None):
    """`box`: left, top, right, bottom of the canvas; past its edge there is air."""
    picture = Image.open(RAW / f'{name}.png').convert('RGBA')

    return np.array(picture.crop(box) if box else picture, float)


def coloured(piece, inks_of, becomes=None):
    """`becomes`: the colours of another scene, one for each of `inks_of`."""
    out = onto(piece, inks_of)
    if becomes is None:
        return out

    number = (out[..., None, :3] == inks_of).all(-1).argmax(-1)

    return np.dstack([becomes[number], out[..., 3]]) * solid(out)[..., None]


def without_specks(piece, least):
    number = parts(solid(piece))

    return piece * ((np.bincount(number.ravel()) >= least)[number] & (number > 0))[..., None]


def laid(under, over):
    return np.where(solid(over)[..., None], over, under)


def packed(name, frames, folder=SPRITES):
    strip = np.concatenate(frames, 1)
    written(picture_of(strip), folder / f'{name}.png')
    print(f'{name}: {len(frames)} frames of {frames[0].shape[1]} x {frames[0].shape[0]}')
