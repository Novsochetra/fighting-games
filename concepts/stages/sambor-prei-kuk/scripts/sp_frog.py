"""The leaf the frog sits on, in the olive of the lotus leaves round it, its edge dark teal and never black. Called by
sp_life.py.
"""
import numpy as np
from PIL import Image

LEAF = [(40, 70, 66), (72, 92, 60), (104, 118, 66), (136, 144, 78), (172, 172, 98)]
INK = (30, 58, 66)


def on_an_olive_leaf(picture):
    values = np.asarray(picture.convert('RGBA')).astype(float)
    solid = values[..., 3] > 0
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    green = solid & (values[..., 1] > values[..., 0] * 1.12) & (values[..., 1] > values[..., 2] * 1.12)
    values[green, :3] = np.array(LEAF, float)[np.digitize(light, (48, 74, 100, 128))][green]
    values[solid & ~green & (light < 44), :3] = INK

    return Image.fromarray(np.rint(values).astype(np.uint8), 'RGBA')
