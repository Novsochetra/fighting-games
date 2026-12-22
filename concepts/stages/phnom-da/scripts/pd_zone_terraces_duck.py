"""The ducks of the terraces' own tank: the canal's duck with a brown line round it and not a black one."""
import numpy as np
from PIL import Image

from pd_art import home


def duck(frame):
    pixels = np.asarray(Image.open(home(f'dress/duck-{frame}.png')).convert('RGBA')).copy()
    dark = (pixels[..., 3] > 0) & (pixels[..., :3].sum(-1) < 90)
    pixels[dark, :3] = (74, 54, 40)

    return Image.fromarray(pixels)


def ducks():
    return {f'duck-{frame}': duck(frame) for frame in range(4)}
