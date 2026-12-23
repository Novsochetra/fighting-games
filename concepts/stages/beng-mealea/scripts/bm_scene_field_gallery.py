"""The wall of the fallen gallery behind the court: courses of squared stones laid one by one down under the
floor they stand on, wherever that lies, the window with its turned bars out of the great tree's painting, and at
its left end what is left of it (bm_scene_field_pier.py) and the heap its stones fell in."""
from pathlib import Path

import numpy as np

from bm_art import onto, palette_of, snapped
from bm_props_matter import blank, edge_of, lay, outlined, put
from bm_props_parts import mossed, patched
from bm_props_shapes import stone
from bm_props_worn import stained
from bm_scene_field_ferns import creeper, fern
from bm_scene_field_heaps import heap, mossy, shown
from bm_scene_field_light import struck, sunlit
from bm_scene_field_pier import post, root, slumped
from bm_scene_field_tones import HEAP_STONE, NEAR_LEAF, ROOT_BARK
from bm_sets_cut import matter

SHEET = Path(__file__).resolve().parents[1] / 'chatgpt/great-tree.png'
# the upper left corner in the zone; the picture goes down behind the ground
AT, SIZE = (372, 116), (238, 92)
# (top row, height) of each course, no two together of one height, and where it is broken off on the left and lies under
# the tree on the right. Over its foot it ends behind the first post of the raiders' deck, so nothing there is a step
COURSES = [(13, 9, 84, 196), (21, 15, 79, 204), (35, 10, 87, 210), (44, 17, 80, 214), (60, 9, 66, 226), (68, 13, 62, 238), (80, 12, 30, 238)]
# the painting's window with its frame, and its place here
WINDOW, WINDOW_AT = (222, 164, 300, 221), (88, 6)
HEAP = [(0, 80), (12, 70), (24, 62), (34, 60), (46, 68), (60, 78), (78, 91)]


def courses():
    random = np.random.default_rng(37)
    out = blank(*SIZE)
    for number, (top, tall, left, right) in enumerate(COURSES):
        x = left - (number % 2) * 3
        # what the stones' rounded corners leave open is the dark of their joints
        out.light[top + 1:top + tall, x + 1:right], out.ink[top + 1:top + tall, x + 1:right] = 0.0, 'stone'
        while x < right:
            wide = int(random.integers(9, 18) if tall < 11 else random.integers(13, 31))
            face = stone(wide + 1, tall, number * 31 + x, base=0.5 + random.uniform(-0.09, 0.08), wear=1, rough=0.12)
            put(out, face, 'odd_stone' if random.random() < 0.12 else 'stone', x, top + (random.random() < 0.12))
            x += wide

    return out


def window():
    part = snapped(SHEET, width=384).crop(WINDOW)

    return matter(part, 'stone moss', lift=0.02)


def wall():
    out = courses()
    bars = window()
    left, top = WINDOW_AT
    # the day shows between its bars, so the courses behind them go
    out.light[top + 13:top + 47, left + 6:left + 72] = np.nan
    lay(out, bars, left, top)
    for x, row, long, seed in ((78, 26, 22, 3), (172, 24, 18, 4), (198, 30, 26, 5), (62, 50, 20, 6)):
        stained(out, x, row, long, seed)

    patched(out, 23, 11)
    mossed(out, 11, 0.7, 4)
    rim = edge_of(out)
    out.light[rim] = np.minimum(out.light[rim], 0.2)

    return in_shade(out, CALM)


# what a wall keeps of its light and shade: less than the stones he stands on, or he would try to climb it
CALM, POST_CALM = 0.58, 0.86


def in_shade(drawing, share):
    """In the cool tones of what stands behind the road, not the kit's own, or it would come forward."""
    green = drawing.ink == 'moss'
    light = 0.3 + (np.clip(drawing.light, 0, 1) * 0.92 - 0.3) * share
    out = shown(np.where(green, np.nan, light), HEAP_STONE)
    out.alpha_composite(shown(np.where(green, light, np.nan), NEAR_LEAF))

    return out


def gallery():
    out = wall()
    out.alpha_composite(shown(slumped(SIZE, AT) * 0.72, HEAP_STONE))
    out.alpha_composite(shown(root(SIZE, AT), ROOT_BARK))
    out.alpha_composite(in_shade(outlined(mossed(post(SIZE, AT), 4, 0.4, 2)), POST_CALM))
    stones = heap(*SIZE, HEAP, 23)
    out.alpha_composite(shown(stones, HEAP_STONE))
    out.alpha_composite(shown(mossy(stones, 8, 0.66, 5), NEAR_LEAF))
    green = np.full(SIZE[::-1], np.nan)
    for x, foot, size, seed in ((30, 60, 13, 7), (69, 70, 14, 4), (8, 74, 11, 3), (164, 78, 14, 9), (212, 80, 12, 2), (88, 44, 10, 6)):
        fern(green, x, foot, size, seed, 0.6)

    for x, top, long in ((92, 14, 20), (176, 13, 30), (184, 14, 15), (204, 26, 22)):
        creeper(green, x, top, long, x, 0.5)

    out.alpha_composite(shown(green, NEAR_LEAF))
    out = sunlit(out, struck(SIZE, *AT, 'court'), shade=0.94)

    return onto(out, palette_of([out], 32))
