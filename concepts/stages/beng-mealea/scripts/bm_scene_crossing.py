"""The Moat Crossing's own scenery, far to near: the sky in still water, the temple that grows, the far
shore, the open water and the lake the raft lies on.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_crossing.py            # all of it
    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_crossing.py shore near # some
"""
import sys

import numpy as np

from bm_art import onto, palette_of, save
from bm_scene_crossing_drip import drips
from bm_scene_crossing_flock import flock, low_flock
from bm_scene_crossing_front import patches
from bm_scene_crossing_front_tall import FLY_INKS
from bm_scene_crossing_gate import outer_gate
from bm_scene_crossing_hut import hut_inks, smoke
from bm_scene_crossing_islets import palms_in_the_wind, tussock_in_the_wind
from bm_scene_crossing_lake import lake, swell
from bm_scene_crossing_landing import head, under_landing
from bm_scene_crossing_mist import drifting
from bm_scene_crossing_open import mid, near, sampan
from bm_scene_crossing_parts import clear
from bm_scene_crossing_shore import shore
from bm_scene_crossing_sky import sky
from bm_scene_crossing_clouds import clouds
from bm_scene_crossing_sparkle import beside, glitter, gust, still_glitter
from bm_scene_crossing_temple import growing
from bm_scene_crossing_water import far_water, onto_foot
from bm_scene_crossing_wet import RAFT_FRAMES
from bm_scene_crossing_wind import leaves_in_the_wind
from bm_scene_crossing_wood import before, smoke as wood_smoke, yonder

FOLDER = 'backdrops/beng-mealea'


def plate():
    over = sky()
    out = clear(over.width)
    out.alpha_composite(over)
    out.alpha_composite(onto_foot(far_water(over)))

    return out


LAYERS = {
    'crossing-sky': plate,
    'crossing-clouds': clouds,
    'crossing-temple': yonder,
    'crossing-wood': before,
    'crossing-glitter': still_glitter,
    'fx/crossing-gust': gust,
    'crossing-shore': shore,
    'crossing-mist': drifting,
    'crossing-mid': mid,
    'crossing-near': near,
    'crossing-gate': outer_gate,
    'lake': lake,
}

# colours too few of a layer's pixels have to be found by themselves: the straw of the hut, in the air; the
# clay and the marigolds of the lamp at the landing
AIR = np.array((207, 224, 189))
KEPT = {'crossing-shore': [np.round(ink + (AIR - ink) * 0.1) for ink in hut_inks().values()][:4],
        'crossing-gate': [np.array((188, 112, 62)), np.array((252, 166, 33))]}

# what plays over a layer, its frames side by side (`flow` in beng-mealea-crossing-scene.js)
FLOWS = {
    'crossing-clouds-flow': flock,
    'crossing-glitter-flow': glitter,
    'crossing-palms-flow': palms_in_the_wind,
    'crossing-sampan-flow': sampan,
    'crossing-shore-flow': leaves_in_the_wind,
    'crossing-temple-flow': lambda: [growing()],
    'crossing-wood-flow': wood_smoke,
}

# what plays by itself in the air, each frame a picture
LOOPS = {
    'smoke': smoke, 'tussock': tussock_in_the_wind, 'egrets': low_flock,
    'drip': lambda: drips(39), 'drip-low': lambda: drips(25), 'landing-water': under_landing, 'lake-head': head,
}


def folded(image, colours=31, kept=()):
    """Onto one palette. `kept` are colours too few pixels have to be found by themselves (the hut's straw)."""
    palette = palette_of([image], colours - len(kept))

    return onto(image, np.vstack([palette, *(np.reshape(colour, (1, 3)) for colour in kept)]))


if __name__ == '__main__':
    wanted = sys.argv[1:]
    for name, make in LAYERS.items():
        if not wanted or name.removeprefix('crossing-') in wanted:
            picture = folded(make(), kept=KEPT.get(name, ()))
            print(save(picture, f'{FOLDER}/{name}.png'), picture.size)

    for name, make in FLOWS.items():
        if not wanted or name.removeprefix('crossing-') in wanted:
            print(save(folded(beside(make())), f'{FOLDER}/{name}.png'))

    for name, make in LOOPS.items():
        for i, frame in enumerate(make() if not wanted or name in wanted else ()):
            save(folded(frame), f'{FOLDER}/fx/crossing-{name}-{i}.png')

    if not wanted or 'pads' in wanted:
        for name, picture in patches().items():
            print(save(folded(picture, 16, FLY_INKS if name.startswith('pads-5') else ()), f'{FOLDER}/fx/crossing-{name}.png').stem, picture.size)

    for name, make in RAFT_FRAMES.items():
        for i in range(3 if not wanted or 'raft' in wanted else 0):
            save(make(i), f'{FOLDER}/fx/crossing-raft-{name}-{i}.png')

    if not wanted or 'swell' in wanted:
        print(save(swell(), f'{FOLDER}/lake-front.png', soft=True))
