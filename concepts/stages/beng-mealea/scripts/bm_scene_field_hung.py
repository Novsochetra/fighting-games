"""The stone on the raiders' derrick: one great block of the gallery's wall, a cooler grey than all that stands behind it,
its upper edge in the day, tied once along and once across."""
import numpy as np

from bm_kit_matter import ramp
from bm_scene_field_bed import Bed
from bm_scene_field_rope import cord, knot, roped
from bm_scene_field_tones import picture
from bm_scene_field_tumble import stone

SIZE = (34, 44)
GREY = ramp('#16303a', '#2b4a50', '#456467', '#64837f', '#8ba597', '#b9c7ac', '#e3e6c8', '#f7f3d6')
# the stone's middle, its size and how it hangs; the knot over it
MIDDLE, STONE, LEAN, KNOT = (17, 31), (28, 24), -4, (17, 4)


def hung_block():
    bed = Bed((0, 0), SIZE)
    stone(bed, *MIDDLE, *STONE, LEAN, 77, 'crack', deep=0)

    held = np.full(SIZE[::-1], np.nan)
    cord(held, [(15, 17), (16, 30), (17, 44)])
    cord(held, [(1, 32), (17, 31), (33, 30)])
    sling = np.full(SIZE[::-1], np.nan)
    for corner in ((6, 19), (27, 18)):
        cord(sling, [KNOT, corner], 1)

    knot(sling, KNOT[0] - 2, KNOT[1] - 4)
    knot(sling, 14, 29)

    tone, solid = np.clip(bed.tone.round(), 0, 7).astype(int), bed.of('stone')
    out = picture(GREY[tone], solid)
    out.alpha_composite(roped(np.where(solid, held, np.nan)))
    out.alpha_composite(roped(sling))

    return out


HUNG = {'field-hung-block': hung_block}
