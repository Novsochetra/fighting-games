"""The heap by the outer gate where the raiders land: a dozen great blocks of the temple's own, under the leaves'
light now and no longer the moat's, with a root of the gate's tree over them. It lies before the heap the
crossing's gate stands on, whose stones are still in the morning."""
import numpy as np

from bm_art import onto, palette_of
from bm_kit_matter import ramp
from bm_scene_field_ferns import fern
from bm_scene_field_heaps import heap, mossy, shown
from bm_scene_field_light import sunlit
from bm_scene_field_roots import limb
from bm_scene_field_tones import NEAR_LEAF, ROOT_BARK

STONES = ramp('#16322b', '#214538', '#30543d', '#3b5e41', '#64754a', '#939255', '#c4b565', '#ecd97f')
# where its upper left corner stands in the zone
AT, SIZE = (-112, 116), (104, 84)
LINE = [(0, 62), (8, 44), (16, 26), (28, 14), (44, 17), (60, 24), (74, 36), (86, 50), (96, 62), (103, 76)]
# few and great first, then what fills the holes between them
SORTS = (
    (420, (13, 18), (9, 12), (0.04, 0.12, 0.2)), (900, (8, 11), (6, 8), (0.08, 0.2, 0.32)),
    (2600, (3.6, 5), (3, 4), (0.1, 0.3, 0.6)), (3000, (2, 2.8), (1.8, 2.3), (0.2, 0.6)),
)


def landing():
    stones = heap(*SIZE, LINE, 44, SORTS)
    out = shown(np.clip(stones * 1.06, 0, 1), STONES)
    bark = np.full(SIZE[::-1], np.nan)
    limb(bark, [(8, 8, 4), (22, 14, 3.8), (36, 26, 3.2), (50, 34, 2.6), (58, 46, 2.2), (60, 58, 1.7), (54, 70, 1.3), (57, 82, 0.9)], 5, 0.6, flow=True)
    limb(bark, [(30, 22, 2.4), (28, 38, 2), (38, 56, 1.6), (36, 74, 1)], 6, 0.56, flow=True)
    out.alpha_composite(shown(bark, ROOT_BARK))
    out.alpha_composite(shown(mossy(stones, 9, 0.7, 5), NEAR_LEAF))
    green = np.full(SIZE[::-1], np.nan)
    for x, foot, size, seed in ((52, 24, 13, 4), (88, 58, 12, 6), (14, 60, 12, 7)):
        fern(green, x, foot, size, seed, 0.62)

    out.alpha_composite(shown(green, NEAR_LEAF))
    y, x = np.mgrid[0:SIZE[1], 0:SIZE[0]]
    out = sunlit(out, (np.abs(x - 34 - y * 0.42) < 15 + 4 * np.sin(y / 4)), shade=0.94)

    return onto(out, palette_of([out], 32))
