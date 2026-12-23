"""The raiders' lookout at the head of the old spans: a perch of split bamboo hung out over the drop from one tall
cane that carries their krama too, before the cool stone of the gallery's end. It is old
cane, grey-green and a tone down, so the light in the door behind it stays the first thing one sees."""
import numpy as np
from PIL import Image

from bm_kit_matter import ramp
from bm_props_bits import beam, cord
from bm_props_decks import plank_ends
from bm_props_matter import blank, outlined, painted, put
from bm_props_parts import girt, knot
from bm_props_wood import bamboo
from bm_scene_field_tones import in_tones, lightness, stretched

# the picture's upper left corner in the zone; below, all is written in the zone's own columns and rows
AT, SIZE = (1016, 48), (90, 98)
# the cane: its left side, its top, the tread it stands on
CANE = (1054, 50, 145)
# weathered cane, and the same in the shade of the leaves
OLD_CANE = ramp('#22352c', '#3b4f38', '#5f6f49', '#898f5c', '#b4b179', '#d8d29a')
IN_SHADE = 0.8


def aged(drawing, share):
    """All of it but its rope in the tones of old cane."""
    image = np.asarray(painted(drawing, 'field')).copy()
    cane = (drawing.ink != 'rope') & (image[..., 3] > 0)
    light = stretched(lightness(image), 32, 226) * share
    image[cane, :3] = in_tones(light, OLD_CANE)[cane]

    return Image.fromarray(image)


def props():
    out = blank(*SIZE)
    at = lambda x, y: (x - AT[0], y - AT[1])
    beam(out, at(1057, 138), at(1026, 104), 4.6, 'bamboo', 4, base=0.5)
    # wedged on the next tread
    beam(out, at(1080, 137), at(1060, 104), 4, 'bamboo', 5, base=0.36)
    # the stays its far end hangs by, over the head of the cane
    cord(out, at(1023, 97), at(1056, 58))
    cord(out, at(1024, 97), at(1055, 74))
    x, top, foot = CANE
    put(out, bamboo(foot - top, 7, x, base=0.6).T, 'bamboo', *at(x, top))
    for row in (57, 74, 103, 134):
        girt(out, row - AT[1], x - AT[0] - 1, x - AT[0] + 8, thick=2)

    return aged(outlined(out, but=('rope',)), IN_SHADE)


def lookout():
    """Three blocks of split bamboo on a cane, a rope rail's end hanging off it."""
    out = blank(48, 24)
    put(out, bamboo(46, 5, 21, base=0.5), 'bamboo', 1, 6)
    plank_ends(out, 48, 9, ink='bamboo', wides=(5, 8), tall=7)
    cord(out, (12, 10), (11, 22))
    for x in (4, 36):
        knot(out, x, 7)

    return aged(outlined(out, but=('rope',)), 1)


LOOKOUT = {'field-lookout-props': props}
