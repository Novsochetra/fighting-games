"""The ravine's heat coming over the marsh, at the moat's last gate:

    moat-heat.png   hot pale air standing over the horizon, thickest low down, none at its left edge: a layer
                    between the far wood and the tower, so what is near stands dark and clear before it

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_heat.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_lib import GAME, rgb

WIDTH, HEIGHT = 660, 196
# the last screen's middle is this far along it, where the heat is at its full strength
FULL = 250
# it thins out again past the gate, so its picture never ends on the sky in a line
THINS = 400
LEVELS = 48
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def risen(value):
    value = np.clip(value, 0, 1)

    return value * value * (3 - 2 * value)


def heat():
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH]
    across = risen(xx / FULL) * risen((WIDTH - xx) / (WIDTH - THINS))

    # thin at the top of the sky, thickest a hand over the wood, then clear again toward our feet
    down = np.interp(yy[:, 0], [0, 40, 100, 150, 172, HEIGHT], [0.34, 0.42, 0.62, 0.72, 0.6, 0.3])[:, None]
    share = across * down
    steps = np.floor(share * LEVELS + BAYER[yy % 4, xx % 4]) / LEVELS
    warm = np.interp(yy[:, 0], [0, 90, 160, HEIGHT], [0, 0.35, 1, 1])[:, None, None]

    values = np.zeros((HEIGHT, WIDTH, 4))
    values[..., :3] = np.array(rgb('#fff2d8')) * (1 - warm) + np.array(rgb('#ffdca6')) * warm
    values[..., 3] = np.clip(steps, 0, 1) * 255
    values[values[..., 3] == 0] = 0

    return Image.fromarray(np.rint(values).astype(np.uint8), 'RGBA')


if __name__ == '__main__':
    heat().save(GAME / 'moat-heat.png', optimize=True)
    print('moat-heat', WIDTH, HEIGHT)
