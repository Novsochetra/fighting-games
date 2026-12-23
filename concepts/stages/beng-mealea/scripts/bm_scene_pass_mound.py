"""What came down through both the hall's floors, heaped where the day falls: two slabs of the vault one walks up onto
over the blocks they broke on, two more that rolled aside.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_mound.py
"""
import numpy as np

from bm_art import save
from bm_props_matter import Drawing, blank, lay
from bm_scene_pass_cellar import stone
from bm_scene_pass_heap import tilted
from bm_scene_pass_ledges import moss
from bm_scene_pass_rubble import rubble
from bm_scene_pass_stone import painted

# its left edge in the zone and its size; its slabs' top is its row 8, and the cellar's floor its row 16
LEFT, WIDE, TALL = 446, 76, 30
TOP, FLOOR = 8, 16
SLABS = ((22, 39, 7, 0.46), (39, 54, 8, 0.4))
# what stands on them, (from, past the last), keeps the day off the slab under it and a little way to its right
UNDER_CRATE = (24, 57)
ROLLED = ((3, 8, 18, 18, 0.5, 6), (55, 9, 68, 19, 0.46, 8), (13, 11, 24, 21, 0.4, 5), (50, 14, 60, 22, 0.38, 7))


def mound():
    out = blank(WIDE, TALL)
    x, y = np.arange(WIDE)[None], np.arange(TALL)[:, None]
    # wider than the slabs, and ragged where it lies on the paving
    foot = FLOOR + 7 - np.abs(x - 38) * 0.2 + 1.6 * np.sin(x * 0.7)
    body = (y > TOP + 3) & (y < foot) & (np.abs(x - 38) < 27)
    lay(out, rubble(WIDE, TALL, 41, where=body, inside=0.7, base=0.44, deep=0.06, form=0.5))
    for left, top, right, low, light, seed in ROLLED:
        lay(out, tilted((left, top, right, low), light, seed), left - 4, top - 4)

    for left, right, deep, light in SLABS:
        stone(out, (left, TOP, right, TOP + deep), light, left)
        # only its worn edge is bright, or all of it is lost in the day that falls there
        out.light[TOP, left:right - 1], out.light[TOP + 1, left:right - 1] = 0.94, 0.62
        out.light[TOP + deep, left:right], out.ink[TOP + deep, left:right] = 0.06, 'slate'

    first, last = UNDER_CRATE
    shaded = ~np.isnan(out.light[TOP + 1:TOP + 3, first:last])
    out.light[TOP + 1:TOP + 3, first:last] = np.where(shaded, out.light[TOP + 1:TOP + 3, first:last] - 0.24, np.nan).clip(0.12)
    # a corner gone from each of their outer ends
    out.light[TOP:TOP + 2, [22, 53]], out.ink[TOP:TOP + 2, [22, 53]] = np.nan, ''
    moss(out, 3, much=0.25)
    low = y > foot + 5

    return Drawing(np.where(low, np.nan, out.light), np.where(low, '', out.ink))


if __name__ == '__main__':
    print(save(painted(mound()), 'backdrops/beng-mealea/dress/pass-mound.png', most=40))
