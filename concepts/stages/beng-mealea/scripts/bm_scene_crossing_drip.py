"""The drops that fall here, out of the mission's own short drip (bm_fx_wet.py): it is higher than anything
they fall from over this water, and would start on the face of the stone and not under it."""
import numpy as np
from PIL import Image

from bm_art import GAME
from bm_scene_crossing_parts import clear

FRAMES, FALLING = 9, {4: 0.46, 5: 0.7}


def drips(tall):
    """It gathers, stretches and lets go on the picture's first rows, falls, and rings on its last."""
    frames = []
    for number in range(FRAMES):
        whole = Image.open(GAME / f'backdrops/beng-mealea/fx/drip-short-{number}.png').convert('RGBA')
        rows = np.flatnonzero(np.asarray(whole)[..., 3].any(1))
        drop = whole.crop((0, rows[0], whole.width, rows[-1] + 1))
        out = clear(whole.width, tall)
        hangs, share = rows[0] < 8, FALLING.get(number)
        top = rows[0] if hangs else round(tall * share) if share else tall - (whole.height - rows[0])
        out.paste(drop, (0, int(top)))
        frames.append(out)

    return frames
