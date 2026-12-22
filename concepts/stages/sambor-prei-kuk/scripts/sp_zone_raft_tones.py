"""The colours a layer of the old moat already stands in the game with. A palette is weighed over the whole picture, so
taking one thing out of it would shift the tones of all that stays; redrawn on its own colours, only what was meant to
change does.
"""
import numpy as np
from PIL import Image

from sp_art import GAME
from sp_layers_west_kit import FOLDER


def standing_tones(*names):
    pictures = [np.asarray(Image.open(GAME / FOLDER / f'{name}.png').convert('RGBA')) for name in names]
    solid = np.concatenate([values[values[..., 3] > 0][:, :3] for values in pictures])

    return np.unique(solid, axis=0).astype(float)
