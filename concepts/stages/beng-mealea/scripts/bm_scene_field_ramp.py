"""The raiders' way up onto their road, painted as one thing where the ground's own picture is taken away: six treads
of new boards climbing on posts over the last of the old quay's stones, open underneath."""
import numpy as np
from PIL import Image

from bm_art import onto, palette_of
from bm_props_matter import blank, outlined, painted
from bm_props_parts import knot, mossed
from bm_scene_field_ferns import fern
from bm_scene_field_hangs import rope_end
from bm_scene_field_heaps import heap, mossy, shown
from bm_scene_field_stair import girted, post, strut, treads
from bm_scene_field_tones import HEAP_STONE, NEAR_LEAF

# the picture's upper left corner in the zone; below, all is written in the zone's own columns and rows
AT, SIZE = (56, 130), (106, 86)
LEVELS = [(60, 76, 176), (76, 92, 168), (92, 108, 160), (108, 124, 152), (124, 140, 144), (140, 156, 136)]
# each post as (its left side, the row it starts under, the row of its foot)
POSTS = [(78, 180, 212), (109, 164, 205), (143, 148, 200)]
# the stones under it, as the line of their tops
HEAP = [(56, 198), (70, 206), (88, 209), (104, 202), (122, 205), (138, 196), (150, 192), (160, 184)]
# the pit it stands in, from one wall to the other: the walls' own blocks are the body's (bm_scene_field_body.py)
PIT = (60, 156)


def frame():
    out = blank(*SIZE)
    at = lambda x, y: (x - AT[0], y - AT[1])
    # two long boards on edge carry the treads, the far one in the shade of the near one
    strut(out, at(80, 200), at(146, 152), 31, base=0.24, thick=5)
    strut(out, at(113, 200), at(147, 172), 32, base=0.3)
    for i, (x, top, foot) in enumerate(POSTS):
        post(out, *at(x, top), foot - AT[1], 90 + i, base=0.54 - 0.03 * (i % 2))

    strut(out, at(73, 181), at(152, 145), 33, base=0.46, thick=6.4)
    girted(out, 184 - AT[1], 105 - AT[0], 158 - AT[0], [x - AT[0] for x, *_ in POSTS[1:]], 41)
    treads(out, LEVELS, AT, 60)
    for x, y in ((112, 158), (146, 142)):
        knot(out, x - AT[0], y - AT[1] + 4)

    rope_end(out, 131 - AT[0], 155 - AT[1], 17)

    return painted(outlined(mossed(out, 4, 0.34, 2, only=('stone',)), but=('rope',)), 'field')


def under():
    """The old stones in the ramp's shade, a step darker than any the day falls on."""
    line = [(x - AT[0], y - AT[1]) for x, y in HEAP]
    stones = heap(*SIZE, line, 51)
    out = shown(stones * 0.78, HEAP_STONE)
    out.alpha_composite(shown(mossy(stones, 8, 0.7, 5) * 0.9, NEAR_LEAF))
    green = np.full(SIZE[::-1], np.nan)
    for x, foot, size, seed in ((98, 206, 15, 4), (134, 201, 13, 9), (64, 206, 12, 2)):
        fern(green, x - AT[0], foot - AT[1], size, seed, 0.44)

    out.alpha_composite(shown(green, NEAR_LEAF))
    pixels = np.asarray(out).copy()
    pixels[:, :PIT[0] - AT[0]] = 0
    pixels[:, PIT[1] - AT[0]:] = 0

    return Image.fromarray(pixels)


def ramp():
    out = Image.new('RGBA', SIZE)
    out.alpha_composite(under())
    out.alpha_composite(frame())

    return onto(out, palette_of([out], 40))


RAMP = {'field-ramp': ramp}
