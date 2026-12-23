"""What is left of a porch in the thicket: one of its square pillars still stands, off its true, its head broken away; the
next came down against it and broke in two, and its capital lies in the ferns."""
import numpy as np
from PIL import Image

from bm_scene_field_bed import CLEAR, Bed
from bm_scene_field_ferns import fern
from bm_scene_field_heaps import mossy, shown
from bm_scene_field_tones import THICKET, WOOD_STONE
from bm_scene_field_tumble import stone

SIZE = (88, 66)
# (middle, row, width, height, how it leans, mark), the hindmost first; the standing one from its foot up
STONES = [
    (50, 52, 19, 27, 5, ''), (52, 30, 18, 20, 4, 'crack'), (54, 17, 21, 9, 7, 'band'), (57, 10, 13, 8, -19, ''),
    (27, 40, 43, 14, -33, 'crack'), (12, 58, 20, 13, 14, 'band'), (33, 60, 23, 12, -8, ''), (71, 58, 22, 14, 21, ''), (60, 62, 17, 10, -5, 'holes'),
]


def lit(bed, face=-0.4, ledge=0.9):
    """Their light, 0 to 1: faces a step down and what looks up at the day a step up, or in the haze they are flat panels."""
    tone = np.where(bed.tone >= 4, bed.tone + ledge, bed.tone + face)

    return np.where(bed.mat == CLEAR, np.nan, np.clip(tone / 7, 0, 1))


def tumbled(size, stones, seed):
    bed = Bed((0, 0), size)
    for i, (x, y, wide, tall, lean, mark) in enumerate(stones):
        stone(bed, x, y, wide, tall, lean, seed + i, mark)

    return lit(bed)


def porch():
    light = tumbled(SIZE, STONES, 71)
    out = Image.new('RGBA', SIZE)
    green = np.full(SIZE[::-1], np.nan)
    fern(green, 78, 60, 15, 4, 0.6)
    out.alpha_composite(shown(green, THICKET))
    out.alpha_composite(shown(light * 0.84, WOOD_STONE))
    out.alpha_composite(shown(mossy(light, 8, 0.5, 3), THICKET))
    green[:] = np.nan
    for x, foot, size, seed in ((5, 64, 12, 3), (24, 66, 13, 8), (52, 66, 11, 5)):
        fern(green, x, foot, size, seed, 0.7)

    out.alpha_composite(shown(green, THICKET))

    return out
