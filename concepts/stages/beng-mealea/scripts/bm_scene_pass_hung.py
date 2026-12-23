"""The roots that hang before a wall a lamp has turned warm. A lamp's round is laid over the zone and is meant for the
stones behind them (bm_scene_pass_lamps.py): a tan root under it would come out red. So these are drawn after it, already
in the zone's own gloom, and warm by themselves, the more the nearer the flame, with a bright edge on its side.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_hung.py

`fx/pass-hung-<root>-lit-<0..2>`: hanging still, swayed one way and the other; `-dark-<0..2>` while the lamp is low. Where
they hang is told to the game in `beng-mealea-passages-hung.js`. Run after bm_scene_pass_roots.py and bm_scene_pass_light.py.
"""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of, save
from bm_scene_hoist_light import hard_light
from bm_scene_pass_amber import STEPS, WEIGHTS, in_amber, steps_of
from bm_scene_pass_parts import LEFT, OVERSCAN
from bm_scene_pass_reach import REACH, near_to
from bm_scene_pass_road import LAMPS
from bm_scene_pass_things import rim_of, toward

# every one: which of the roots it is, its picture's corner in the zone, the lamp it hangs over
HUNG = ((2, (89, 24), 0), (1, (201, 40), 1), (0, (233, 32), 1), (3, (831, 32), 5))
# never as bright as the wall behind it, or it would be lost on it
MOST, RIM = 4, 2


def hung(which, corner, lamp, side, lit):
    image = Image.open(home_of(BACKDROPS / f'dress/pass-roots-{which}{side}.png')).convert('RGBA')
    shade = np.asarray(Image.open(BACKDROPS / 'fx/pass-shade.png').convert('RGB')).astype(float)
    pixels, (left, top) = np.asarray(image).copy(), corner
    tall, wide = pixels.shape[:2]
    part = slice(top, top + tall), slice(left - LEFT, left - LEFT + wide)
    solid = pixels[..., 3] > 0
    seen = hard_light(pixels[..., :3].astype(float), shade[OVERSCAN:][part])
    if lit:
        level = np.minimum(steps_of(near_to(LAMPS[lamp], REACH[lamp]) * 0.8)[part], MOST)
        way = tuple(axis[part] for axis in toward(LAMPS[lamp]))
        edge = (rim_of(solid.astype(int), way) == 1) & (seen @ WEIGHTS > 0.2)
        seen = in_amber(seen, np.where(level > 0, np.minimum(level + RIM * edge, STEPS), 0))

    pixels[..., :3] = np.where(solid[..., None], seen.round().clip(0, 255), 0)

    return Image.fromarray(pixels)


if __name__ == '__main__':
    for i, (which, corner, lamp) in enumerate(HUNG):
        for turn, side in enumerate(('', '-1', '-2')):
            for name, lit in (('lit', True), ('dark', False)):
                print(save(hung(which, corner, lamp, side, lit), f'backdrops/beng-mealea/fx/pass-hung-{i}-{name}-{turn}.png', soft=True))
