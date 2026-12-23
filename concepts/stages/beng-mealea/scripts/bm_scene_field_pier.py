"""Where the gallery's wall broke off beside the raiders' high deck: one door post of it still stands and bears the end of
the old span on its corbel, a stone of it has a notch for that one's strut; past it the wall is down to its foot, a block
slumped on what is left, a root come down over that."""
import numpy as np

from bm_props_matter import blank, put
from bm_props_shapes import crack, stone
from bm_scene_field_bed import CLEAR, Bed
from bm_scene_field_roots import limb
from bm_scene_field_tumble import stone as tumbled

# all in the zone's own columns and rows. The post's stones from the top down, each (left, top, width, height): the slab and
# the corbel the span lies on, then its shaft, no two courses of a height
POST = [(411, 148, 27, 7), (414, 154, 22, 5), (416, 158, 18, 12), (417, 169, 18, 8), (415, 176, 20, 17)]
# the strut's stone: its left end stands up before the strut's foot
NOTCH = (404, 160, 15, 8)
SLUMPED = [(449, 170, 23, 14, 17, 5), (438, 180, 12, 8, -9, 11), (459, 157, 14, 10, -6, 21)]
ROOT = [(470, 124, 2.2), (462, 138, 2.4), (455, 152, 2.2), (449, 163, 2), (441, 172, 1.6), (439, 184, 1.2), (434, 192, 0.8)]


def post(size, at):
    out = blank(*size)
    for i, (left, top, wide, tall) in enumerate(POST):
        face = stone(wide, tall, 311 + i * 7, base=(0.66, 0.46, 0.56, 0.5, 0.48)[i], wear=1, rough=0.12)
        put(out, face, 'odd_stone' if i == 3 else 'stone', left - at[0], top - at[1])

    left, top, wide, tall = NOTCH
    put(out, stone(wide, tall, 337, base=0.58, wear=0), 'stone', left - at[0], top - at[1])
    x, y = left - at[0], top - at[1]
    # the cut the strut stands in, and the stone's own shade on the post under it
    out.light[y + 1:y + 3, x + 4:x + 8] = ((0.12, 0.2, 0.3, 0.4), (0.7, 0.8, 0.8, 0.6))
    out.light[y, x + 4:x + 8] = np.nan
    out.light[y + tall:y + tall + 3, x + wide - 3:x + wide + 3] = 0.24
    crack(out.light, (424 - at[0], 160 - at[1]), 8, 3)

    return out


def slumped(size, at):
    """The light of the blocks that came down; NaN is air."""
    bed = Bed(at, size)
    for left, top, wide, tall, lean, seed in SLUMPED:
        tumbled(bed, left, top, wide, tall, lean, seed, 'crack' if wide > 20 else '')

    return np.where(bed.mat == CLEAR, np.nan, np.clip(bed.tone / 7, 0, 1))


def root(size, at):
    way = [(x - at[0], y - at[1], half) for x, y, half in ROOT]

    return limb(np.full(size[::-1], np.nan), way, 91, 0.42, contrast=0.36, ink=0.08, flow=True)
