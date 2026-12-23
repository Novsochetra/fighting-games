"""What the wind moves on the far shore, in frames that play over its strip: the tables of leaves of the
silk-cotton that stands in the open, one after the other, the heads of two palms; and who is on the bank."""
from bm_inks import SUN
from bm_scene_crossing_grove import WIDE, giant_leaves
from bm_scene_crossing_parts import clear, sunlit
from bm_scene_crossing_shore import BLOWN, blown
from bm_scene_crossing_spits import alive

# the box of the shore's strip they stand in: left, top, right, foot
BOX = (92, 60, 492, 146)
# how far each table leans, and the palms, frame by frame: the wind reaches the near side first
GUSTS = (((0, 0, 0), 0), ((1, 0, 0), 1), ((1, 1, 1), 1), ((0, 1, 1), 0))


def palm_heads(lean):
    out = clear(WIDE)
    for number in BLOWN:
        blown(out, number, lean)

    return out


def leaves_in_the_wind():
    frames = []
    for beat, (leans, lean) in enumerate(GUSTS):
        out = sunlit(giant_leaves(palm_heads(lean), leans), SUN['moat'], 0.2, 1)
        out.alpha_composite(alive(WIDE, beat))
        frames.append(out.crop(BOX))

    return frames
