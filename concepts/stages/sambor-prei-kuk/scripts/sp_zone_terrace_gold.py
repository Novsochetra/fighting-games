"""The low gold that comes onto the sanctuary's tower as the lions' fight turns (`fx/te-gold`): added by the game over
the tower's own pixels, in three whole steps, only where the sun on the left already strikes them, so that the shade
between keeps its teal.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_terrace_gold.py
"""
import numpy as np
from PIL import Image

from sp_art import GAME

FOLDER = GAME / 'backdrops/sambor-prei-kuk'
# the tower within its layer
TOWER = (134, 10, 246, 150)
# how bright a pixel is already, from where each step of the gold is on it, and what it adds
STEPS = [(92, (34, 18, 2)), (124, (66, 37, 4)), (158, (92, 58, 10))]


def gold():
    values = np.asarray(Image.open(FOLDER / 'sanctuary.png').convert('RGBA').crop(TOWER)).astype(int)
    solid = values[..., 3] > 127
    bright = values[..., :3] @ np.array([0.3, 0.55, 0.15])
    # less of it toward the tower's far side, a pier of it at a time
    across = np.arange(values.shape[1]) // 8 * 8 / values.shape[1]
    bright -= np.clip(across - 0.35, 0, 1)[None] * 70
    out = np.zeros((*bright.shape, 3), np.uint8)
    for least, colour in STEPS:
        out[solid & (bright > least)] = colour

    return Image.fromarray(out, 'RGB')


if __name__ == '__main__':
    gold().save(FOLDER / 'fx/te-gold.png', optimize=True)
