"""The raiders' two plank walks over the gallery's water, from the side: long boards laid end to end on squared bearers,
whose sawn ends show under them, and round posts lashed to those that go on down through the water to the paving.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_planks.py
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import noise
from bm_props_matter import blank, outlined, painted
from bm_scene_pass_tones import turned

TALL = 25
# a board's rows from the top, its line first: its worn edge, its side, its lower edge in the shade
BOARD = (0.9, 0.92, 0.66, 0.54, 0.42, 0.06)
# a bearer's end inside its line: its grain, bent as the tree's rings are, light where the saw went last
BEARER = ((0.6, 0.6, 0.34, 0.5), (0.6, 0.34, 0.54, 0.34), (0.3, 0.5, 0.34, 0.26))
# across a post, its line on both sides, from the side the day is on
POST = (0.3, 0.42, 0.72, 0.58, 0.48, 0.36, 0.24, 0.2)
# (how wide, where its boards meet, its bearers, its posts as (x, how far down), seed)
WALKS = {
    32: (32, (18,), (14,), ((2, 25), (22, 25)), 5),
    48: (48, (17, 33), (13, 31), ((2, 25), (21, 19), (39, 25)), 8),
}


def boards(out, wide, meets, seed):
    """No two of them lie quite level, and their grain runs along them."""
    grain = noise((max(wide, 32), 16), (7, 1.2), seed)
    ends = (0, *meets, wide)
    for i, (left, right) in enumerate(zip(ends, ends[1:])):
        drop = i % 2
        for down, light in enumerate(BOARD):
            row = drop + down
            streaks = 0.13 * np.sign(grain[down + 5 * i, left:right]) * (np.abs(grain[down + 5 * i, left:right]) > 0.3) * (1 < down < 5)
            out.light[row, left:right], out.ink[row, left:right] = light + 0.05 * (i % 2) + streaks, 'new_timber'

        # a sawn end is pale on the side of the day, and dark where the next board begins
        out.light[2 + drop:4 + drop, left + (left == 0)] = 0.84
        if right < wide:
            out.light[drop:6 + drop, right - 1] = 0.08


def post(out, left, foot):
    """A round pole, a turn of rope where it takes the boards, and the shade of those on it."""
    for i, light in enumerate(POST):
        out.light[5:foot, left + i], out.ink[5:foot, left + i] = light, 'new_timber'

    out.light[5:8, left:left + 8] *= 0.6
    for row in (8, 10):
        out.light[row, left:left + 8], out.ink[row, left:left + 8] = (0.4, 0.6, 0.9, 0.7, 0.86, 0.66, 0.4, 0.3), 'rope'
        out.light[row + 1, left:left + 8] = 0.14


def walk(wide, meets, bearers, posts, seed):
    out = blank(wide, TALL)
    for left, foot in posts:
        post(out, left, foot)

    for left in bearers:
        out.light[5:11, left:left + 6], out.ink[5:11, left:left + 6] = 0.06, 'new_timber'
        out.light[7:10, left + 1:left + 5] = BEARER

    boards(out, wide, meets, seed)

    return outlined(out, but=('rope',))


if __name__ == '__main__':
    for wide, spec in WALKS.items():
        picture = Image.fromarray(turned(np.asarray(painted(walk(*spec), 'pass'))))
        print(save(picture, f'backdrops/beng-mealea/decks/plank-walk-{wide}.png'))
