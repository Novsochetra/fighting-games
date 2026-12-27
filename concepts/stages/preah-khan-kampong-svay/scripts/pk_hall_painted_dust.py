"""The splashes of the galleries' pools (`pk_fx_splash.py`) in the halls' brown water, and the browns of their stones for the pictures
that had the old zone's grey-green (`pk_hall_painted_fall.py`). What a slab of roof strikes out of the floor and what pours out where
it tears is `pk_pixellab_stone_dust.py`'s, what comes up under feet and bodies `pk_pixellab_feet.py`'s.

    ~/flux3-env/bin/python pk_hall_painted_dust.py
"""
import numpy as np
from PIL import Image

from pk_sheet import OUT as GAME
from pk_sheet import picture_of
from pk_wall_painted_save import written

# dark to light: the grey-green of the old zone, the brown it had first, which was paler than the stones it comes off, and the one
# it has
GREY = ((127, 117, 92), (160, 147, 113), (192, 179, 142))
PALER = ((116, 80, 56), (152, 108, 74), (188, 140, 96))
BROWN = ((102, 70, 48), (134, 94, 63), (166, 120, 81))
SPLASHES = ('pkSplash', 'pkPlop')
# foam, water with light on it, water, and its shade: in the halls no lighter than the evening on their stones
GREEN = ((246, 226, 192), (169, 194, 173), (111, 148, 136), (53, 89, 90))
HALL = ((190, 143, 89), (138, 90, 52), (102, 65, 42), (46, 29, 22))


def opened(path):
    return np.array(Image.open(path).convert('RGBA')).astype(float)


def brown(art, tones=((*GREY, *PALER), (*BROWN, *BROWN))):
    """A picture that is brown already stays as it is."""
    out = art.copy()
    for old, new in zip(*tones):
        out[(art[..., :3] == old).all(-1), :3] = new

    return out


if __name__ == '__main__':
    sheets = GAME.parents[1] / 'sprites' / 'fx'
    for name in SPLASHES:
        written(picture_of(brown(opened(sheets / f'{name}.png'), (GREEN, HALL))), sheets / f'{name}Brown.png')
    print(', '.join(SPLASHES))
