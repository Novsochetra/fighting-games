"""Her light as it crosses the mouth of the hoist's shaft: the flame of the passages turned round, as here it goes to the
left, in a round of jade on the wall behind it; and what of that falls on whatever it goes by behind, the masts, the rope
and the deck's posts. Light on black, laid on with the canvas's `lighter`.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_hoist_her.py

`ride/hoist-her-<turn>`, its heart in the middle of both, and `ride/hoist-her-near`.
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_fx_her import HEART, HAZE, REACH
from bm_fx_lamps import hollow
from bm_fx_tools import lit_by, on_grid
from bm_save import BACKDROPS

FOLDER = 'backdrops/beng-mealea/ride'
FRAMES, ROUND, NEAR = 4, 104, 76
# how much of the halls' round of light is left on the shaft's far wall, breath by breath
BREATHS = (1.0, 1.07, 1.12, 1.05)
WALL = np.vstack([HAZE, [(30, 76, 52)]])


def round_of(width, colours, breath=1.0):
    x, y = on_grid(width, width)
    cover = hollow(width, width, 6, 1, power=1.3) * np.clip((np.hypot(x, y) + 2) / 7, 0, 1)

    return np.asarray(lit_by(np.clip(cover * breath, 0, 1), colours)).astype(int)


def her_light(turn):
    out = round_of(ROUND, WALL, BREATHS[turn])
    flame = np.asarray(Image.open(BACKDROPS / f'fx/her-light-{turn}.png').convert('RGBA'))[:, ::-1].astype(int)
    top, left = ROUND // 2 - REACH, ROUND // 2 - HEART
    part = np.s_[top:top + flame.shape[0], left:left + flame.shape[1]]
    out[part] = np.where((flame[..., 1] > out[part][..., 1])[..., None], flame, out[part])

    return Image.fromarray(out.astype(np.uint8))


def near_her():
    return Image.fromarray(round_of(NEAR, HAZE * 0.8).astype(np.uint8))


if __name__ == '__main__':
    for turn in range(FRAMES):
        print(save(her_light(turn), f'{FOLDER}/hoist-her-{turn}.png', soft=True))

    print(save(near_her(), f'{FOLDER}/hoist-her-near.png', soft=True))
