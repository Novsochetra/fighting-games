"""What a fall throws up, in the light of the old city: the brick dust gold where the sun is on its puffs
and teal grey in their creases and under them (`gilded`, used by `sp_topples.py fx`), and a splash of
the Fig Ruin's own green water with white foam (`sprites/fx/spSplash.png`) for what lands in a seep.

    python3 sp_zone_fig_fx.py
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_topples_shape import picture, values

# light to dark: the sun pale on the top of a puff, brick ground fine in its body, cool grey brown under it
DUST = np.array([(240, 222, 188), (218, 184, 146), (182, 144, 112), (134, 116, 104), (92, 96, 98)], float)
WATER = np.array([(34, 64, 62), (58, 98, 90), (78, 124, 112), (126, 164, 148), (210, 224, 204), (246, 246, 234)], float)


def ramped(image, ramp):
    """each pixel put on `ramp` by its lightness among the picture's own"""
    array = values(image).astype(float)
    solid = array[..., 3] > 0
    light = array[..., :3] @ (0.3, 0.59, 0.11)
    tones = np.unique(np.rint(light[solid]))
    rank = np.searchsorted(tones, np.rint(light)) / max(1, len(tones) - 1)
    steps = np.clip(np.rint(rank * (len(ramp) - 1)), 0, len(ramp) - 1).astype(int)
    array[solid, :3] = ramp[steps[solid]]

    return picture(array)


def gilded(frames):
    return [ramped(frame, DUST[::-1]) for frame in frames]


def fig_splash():
    splash = Image.open(art.GAME / 'sprites/fx/splash.png').convert('RGBA')
    out = ramped(splash, WATER)
    out.save(art.GAME / 'sprites/fx/spSplash.png', optimize=True)
    print('spSplash', out.size)


if __name__ == '__main__':
    fig_splash()
