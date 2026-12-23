"""The raiders' oil lamp where there was no room for a pole: a clay bowl set down on a fallen block.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_bowls.py
"""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, save
from bm_props_matter import blank
from bm_scene_pass_cellar import stone
from bm_scene_pass_stone import painted

DRESS = 'backdrops/beng-mealea/dress'
# where the bowl lies in its own picture, and where it goes: its flame's foot is then on the third row
BOWL, SPOT, SIZE = (2, 7, 15, 18), (7, 0), (24, 24)


def picture(name):
    return Image.open(home_of(BACKDROPS / f'dress/{name}.png')).convert('RGBA')


def on_a_block():
    """On one block that fell and stayed as it came down, dark, as its own lamp is all the light on it."""
    out = Image.new('RGBA', SIZE)
    out.alpha_composite(painted(block()))
    out.alpha_composite(picture('pass-lamp-floor-dark').crop(BOWL), SPOT)

    return out


def block():
    """Its right corner off and lying beside it, a crack down from the break, the side away from the day in shade."""
    out = blank(*SIZE)
    stone(out, (0, 9, 19, 24), 0.4, 6)
    out.light[9, 1:15], out.light[10, 1:14] = 0.84, 0.56
    out.light[11:23, 13:18] -= 0.12
    out.light[9:24, 0] = 0.08
    for row, reach in ((9, 5), (10, 4), (11, 3), (12, 2), (13, 1)):
        out.light[row, 19 - reach:19] = np.nan
        out.light[row, 18 - reach] = 0.6
        out.light[row, 19 - reach] = 0.08

    for row, column in ((14, 14), (15, 14), (16, 13), (17, 13), (18, 12), (19, 12)):
        out.light[row, column] = 0.06
        out.light[row, column + 1] = 0.5

    stone(out, (18, 18, 24, 24), 0.36, 9)
    out.light[18, 18:23] = 0.66
    out.light[18:24, 18] = 0.08

    return out


if __name__ == '__main__':
    print(save(on_a_block(), f'{DRESS}/pass-lamp-block-dark.png', soft=True))
