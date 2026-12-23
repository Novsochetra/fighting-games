"""The steps out of the court at the great tree's foot: two stones of the gallery as they fell, no two of a size, one of
them split, what broke off them wedged under their sides, and a root that came down over the upper one long after."""
import numpy as np

from bm_scene_field_bed import Bed
from bm_scene_field_heaps import shown
from bm_scene_field_moss import cushion, sheet, threads
from bm_scene_field_roots import curve
from bm_scene_field_tails import rooted, tail
from bm_scene_field_tones import NEAR_LEAF, TREE_BARK
from bm_scene_field_tumble import stone

# (left, top, width, height, lean, mark, matter, how many steps lighter it lies), the hindmost first: the two whose tops
# are walked on, at 32 and 16, lie level
STONES = [
    (652, 158, 15, 20, 17, '', 'stone', 0), (649, 169, 18, 17, -9, 'crack', 'stone', -0.4),
    (634, 152, 22, 19, 0, 'crack', 'stone', 0.9), (641, 169, 15, 16, 8, '', 'ochre', 0.4),
    (617, 168, 27, 17, 0, 'band', 'stone', 0.9), (611, 178, 10, 8, 24, '', 'stone', 0.2), (643, 179, 9, 6, -14, '', 'stone', 0),
]
ROOT = [(660, 139, 1.6), (655, 146, 1.6), (648, 151, 1.6), (643, 158, 1.5), (645, 166, 1.4), (639, 174, 1.2), (636, 183, 1)]
# the wet the spring leaves on them (bm_scene_field_spring.py): (column, from, to)
WET = [(635, 154, 168), (636, 154, 162), (620, 170, 183), (621, 170, 178), (617, 172, 182)]


def treads(size, at):
    bed = Bed(at, size)
    for i, (x, y, wide, tall, lean, mark, mat, lift) in enumerate(STONES):
        stone(bed, x + wide / 2, y + tall / 2, wide, tall, lean, 131 + i * 7, mark, mat, lift)

    for x, start, end in WET:
        bed.tone[start - at[1]:end - at[1], x - at[0]] -= 1.2

    out = bed.picture()

    green = np.full(size[::-1], np.nan)
    for i, (deep, *points) in enumerate(((4, (636, 152), (643, 152)), (5, (619, 168), (629, 168)), (3, (611, 180), (619, 183)), (3, (650, 170), (660, 168)))):
        cushion(green, [(x - at[0], y - at[1]) for x, y in points], deep, 41 + i)

    sheet(green, 638 - at[0], 173 - at[1], 9, 12, 6)
    threads(green, [(625 - at[0], 172 - at[1], 8), (651 - at[0], 158 - at[1], 9)], 9)
    out.alpha_composite(shown(green, NEAR_LEAF))

    light = np.full(size[::-1], np.nan)
    line = curve([(x - at[0], y - at[1], half) for x, y, half in ROOT])
    tail(light, line)
    rooted(light, line)
    out.alpha_composite(shown(light, TREE_BARK))

    return out
