"""The bamboo by the Dry Forest's spirit house in the morning's air: the shared `bamboo-clump`, its head going over by a
pixel and back, what is under it a little after, its foot still.

    dress/fo-bamboo-0..3.png

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_sway.py
"""
import numpy as np
from PIL import Image

from sp_zone_forest_ink import ART, saved

FRAMES = 4
# rows from the top that stir
HEAD = 84


def swayed(array, frame):
    """each row goes over as one, the higher the farther, the head's beat ahead of what is under it"""
    out, height = np.zeros_like(array), array.shape[0]
    turn = frame * 2 * np.pi / FRAMES
    for y in range(height):
        reach = max(0, 1 - y / HEAD)
        step = round(1.45 * reach * np.sin(turn - 0.9 * (1 - reach)))
        out[y] = np.roll(array[y], step, axis=0)

    return out


if __name__ == '__main__':
    still = np.asarray(Image.open(ART / 'dress/bamboo-clump.png').convert('RGBA')).copy()
    still = np.pad(still, ((0, 0), (2, 2), (0, 0)))
    for number in range(FRAMES):
        saved(swayed(still, number), f'dress/fo-bamboo-{number}.png')
