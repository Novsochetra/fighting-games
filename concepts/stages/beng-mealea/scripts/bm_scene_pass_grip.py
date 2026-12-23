"""The roots that hold the block over the last camp (bm_scene_pass_held.py): pale bark with a line of its own."""
import numpy as np

from bm_kit_matter import ramp
from bm_props_lines import grow
from bm_props_matter import blank
from bm_props_roots import HAIRS
from bm_scene_pass_bed import SIZE

# the roots and the vault's stones over them are drawn so many columns in, as the block's bed is wider than they are
ASIDE = 9
# bark in the half-light, from the side turned from it to its edge
BARK = ramp('#2e3236', '#4a4a46', '#6f6a5c', '#978d75', '#b9ad90', '#d6cdb0')
# two behind it, two that part over its face, and one down its left: that one and one of the two go on down the wall
BEHIND = ((((5, 0), (3, 12), (7, 24), (2, 40), (3, 50)), (4.4, 1)), (((33, 0), (35, 14), (32, 25), (36, 42), (34, 58), (37, 70)), (4, 1)))
TWIST = ((((19, 0), (25, 8), (19, 17), (24, 27), (29, 38), (26, 48), (30, 60), (27, 72), (29, 82)), (4.6, 1)),
         (((25, 0), (19, 8), (25, 17), (20, 27), (17, 37), (20, 46), (18, 53)), (4, 1)))
FRONT = (((11, 0), (13, 13), (9, 25), (12, 36), (7, 46), (9, 58), (5, 68), (6, 76)), (4.8, 1))
TIPS = (((29, 58), (33, 64), (34, 72)), ((8, 60), (12, 66), (11, 73)))


def in_bark(drawing):
    """Roots in their own few tones, a line all round them."""
    solid = ~np.isnan(drawing.light)
    steps = (np.nan_to_num(drawing.light).clip(0, 1) * (len(BARK) - 1)).round().astype(int)
    out = np.zeros((*solid.shape, 4), np.uint8)
    out[solid, :3], out[solid, 3] = BARK[steps][solid], 255

    return out


def aside(branches):
    return [([(x + ASIDE, y) for x, y in points], thick) for points, thick in branches]


def wound(out, pair, seed):
    """Two strands wound once round each other, then apart."""
    (first, thick), (second, other) = aside(pair)
    grow(out, first, thick, seed)
    grow(out, second, other, seed + 1)

    return grow(out, first, thick, seed, part=(0.1, 0.28))


def grown_in(out, branches, seed):
    for i, (points, thick) in enumerate(aside(branches)):
        grow(out, points, thick, seed + i)

    return out


def hairy(out, seed, hairs=HAIRS):
    for i, (points, _) in enumerate(aside([(one, None) for one in hairs])):
        grow(out, points, (1.4, 1), seed + i, press=False)

    return out


def strands(*draw):
    out = blank(*SIZE)
    for one in draw:
        one(out)

    return in_bark(out)
