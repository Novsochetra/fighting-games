"""The set pieces the game draws by name, out of the second paintings (chatgpt/): the thorn fences, the
raft and its two landings, the wrecks of the dugouts (bm_scene_crossing_dugouts.py has those afloat), the
hoist and its gear, the raiders' timber in the rubble field. One pixel is one world pixel; the numbers that go with them are in src/data/boats.js,
beng-mealea-sprites.js, heap-prop-sprites.js and backdrops/beng-mealea-passages-pieces.js (the winch).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_sets.py [name ...]
"""
import sys

import numpy as np
from PIL import Image

from bm_art import save
from bm_props_matter import grounded
from bm_sets_cut import in_zone
from bm_sets_field import block, cart, derrick, shelf
from bm_sets_gear import counterweight, head_frame, mast, rope, winch
from bm_sets_hoist import hoist, hoist_lit
from bm_sets_raft import raft
from bm_sets_stages import far_stage, near_stage
from bm_sets_thicket import heap
from bm_sets_thorns import FENCES
from bm_sets_wrecks import old_wreck, wreck

BOATS, LAKE = 'sprites/boats', 'sprites/lake'
ROOT = 'backdrops/beng-mealea'
DRESS, RIDE = f'{ROOT}/dress', f'{ROOT}/ride'


def row(pictures):
    return Image.fromarray(np.hstack([np.asarray(picture) for picture in pictures]))


def frames(make, count, zone):
    return row([in_zone(make(i), zone) for i in range(count)])


def states(makes, zone):
    return row([in_zone(make(), zone) for make in makes])


SETS = {
    f'{LAKE}/bm-fence': lambda: states(FENCES, 'moat'),
    f'{LAKE}/bm-fence-field': lambda: states(FENCES, 'field'),
    f'{LAKE}/bm-fence-roof': lambda: states(FENCES, 'roof'),
    f'{LAKE}/bm-fence-pass': lambda: states(FENCES, 'pass'),
    **{f'{DRESS}/{zone}-thorns': lambda zone=zone: grounded(in_zone(heap(), zone), zone) for zone in ('moat', 'field', 'pass')},
    f'{DRESS}/field-derrick': lambda: in_zone(derrick(), 'field'),
    f'{DRESS}/derrick-block': lambda: in_zone(block(), 'field'),
    f'{DRESS}/hide-block-cart': lambda: grounded(in_zone(cart(), 'field'), 'field'),
    f'{DRESS}/pass-winch': lambda: grounded(in_zone(winch(), 'pass'), 'pass'),
    f'{DRESS}/heap-winch': lambda: grounded(in_zone(winch(), 'heap'), 'heap'),
    f'{DRESS}/heap-head-frame': lambda: in_zone(head_frame(), 'heap'),
    f'{ROOT}/decks/shelf-48': lambda: in_zone(shelf(), 'field'),
    f'{RIDE}/hoist': lambda: in_zone(hoist(), 'pass'),
    **{f'{RIDE}/hoist-lit-{i}': lambda i=i: in_zone(hoist_lit(i), 'pass') for i in range(3)},
    f'{RIDE}/hoist-rope': lambda: in_zone(rope(), 'pass'),
    f'{RIDE}/hoist-mast': lambda: in_zone(mast(), 'pass'),
    f'{RIDE}/counterweight': lambda: in_zone(counterweight(), 'pass'),
    f'{BOATS}/bm-raft': lambda: in_zone(raft(), 'moat'),
    f'{BOATS}/bm-dugout-wreck': lambda: in_zone(wreck(), 'moat'),
    f'{BOATS}/bm-dugout-old-wreck': lambda: in_zone(old_wreck(), 'moat'),
    f'{LAKE}/bm-stage-near': lambda: frames(near_stage, 4, 'moat'),
    f'{LAKE}/bm-stage-far': lambda: frames(far_stage, 4, 'moat'),
}

if __name__ == '__main__':
    wanted = sys.argv[1:]
    for path, make in SETS.items():
        if not wanted or any(name in path for name in wanted):
            picture = make()
            save(picture, f'{path}.png', 64, soft=DRESS in path)
            print(path, picture.size)
