"""The heart of the Naga Causeway's far shore: the whole fallen temple on its island. Pale blue-grey stone,
cream where the morning strikes it, moss gone gold. From the left: the open posts of its west gallery, the
great tower on its steps with one side of it down, the heap that side made over a hall, and half of the east
tower, the rest of it in a long slide over its gallery."""
from functools import cache

import numpy as np
from PIL import Image

from bm_kit_matter import ramp
from bm_pieces import WEIGHTS
from bm_scene_causeway_fallen import broken, heap, mossed, slanted
from bm_scene_causeway_halls import colonnade, gallery
from bm_scene_causeway_ruin import MOSS as MOSSY, Ruin, stair, terrace, tower

STONE = ramp('#558794', '#6c9aa1', '#8ab2b0', '#abc8ba', '#cddbbe', '#ece8c0', '#fdf5d0')
MOSS = ramp('#669a88', '#86ae87', '#a6c07f', '#c4cf8a', '#dfdd9c', '#f7efbf')
WIDE, TALL = 640, 216
# the row its walls stand on, a little over the water
GROUND = 142


def light_of(pixels):
    return pixels[..., :3].astype(float) @ WEIGHTS


def onto_ramp(light, colours, low, high):
    share = np.clip((light - low) / (high - low), 0, 0.999)

    return colours[(share * len(colours)).astype(int)]


def west(ruin):
    colonnade(ruin, 34, GROUND, 4, fallen=(1,))
    gallery(ruin, 66, 104, GROUND)
    broken(ruin, ((98, 122), (104, 132), (110, 142)), (92, 120, 112, 136), 3)


def great_tower(ruin):
    """It stood highest of all; its east side has come away from the crown down to the second storey."""
    foot = terrace(ruin, 146, GROUND, 46, 3)
    stair(ruin, 146, foot + 1, GROUND)
    tower(ruin, 146, foot, 19, 21, (12, 11, 9, 7), crown=False)
    broken(ruin, ((118, 40), (118, 60), (138, 61), (142, 69), (152, 74), (159, 82), (165, 92), (170, 106)), (116, 36, 188, 106), 5)


def fallen_side(ruin):
    """What came down of it lies over the hall that joined the two towers: one end of the hall still shows."""
    gallery(ruin, 214, 262, GROUND - 5, 13, 8)
    broken(ruin, ((222, 112), (218, 126), (212, 138)), (210, 114, 214, 137), 6)
    heap(ruin, ((166, 126), (176, 114), (184, 111), (197, 116), (210, 124), (226, 131), (246, 137), (262, 141)), GROUND + 1, 8)
    slanted(ruin, (178, 110), (204, 127), 4)
    slanted(ruin, (232, 124), (214, 138), 4, 3)


def east_tower(ruin):
    """Half of it is left: its body, and one storey that breaks off down its east side to the door."""
    foot = terrace(ruin, 280, GROUND, 30, 1)
    tower(ruin, 280, foot, 15, 18, (10, 9), crown=False)
    broken(ruin, ((272, 92), (276, 99), (285, 106), (290, 114), (296, 122), (301, 138)), (262, 88, 314, 138), 14)


def east(ruin):
    """The rest of it lies in one long slide over its gallery, a storey of it still whole, on its side."""
    gallery(ruin, 318, 346, GROUND, 12, 8)
    broken(ruin, ((336, 122), (342, 130), (350, 142)), (328, 118, 356, 139), 9)
    slide = ((288, 126), (298, 120), (308, 123), (322, 129), (338, 135), (352, 137), (368, 141))
    heap(ruin, slide, GROUND + 1, 11, 0.3)
    slanted(ruin, (294, 116), (318, 130), 4)
    lying_storey(ruin, 324, 126)
    slanted(ruin, (356, 134), (344, 141), 3, 3)


def lying_storey(ruin, left, top):
    """The crown and the last storey, fallen on their side: the cornice upright, the door flat, the bud at its end."""
    ruin.box(left, top, left + 3, top + 12, (5.6, 4.6, 3))
    ruin.box(left + 3, top + 1, left + 12, top + 11, (3.6, 3.2, 2.4))
    ruin.box(left + 4, top + 4, left + 10, top + 8, 0.4)
    ruin.row(top + 1, left + 3, left + 12, 6)
    ruin.box(left + 12, top + 1, left + 14, top + 12, 5)
    for i, half in enumerate((4, 4, 3, 2)):
        ruin.box(left + 14 + i, top + 6 - half, left + 15 + i, top + 7 + half, 4.4 - i % 2 * 1.4)
        ruin.row(top + 6 - half, left + 14 + i, left + 15 + i, 6)


@cache
def temple():
    ruin = Ruin(WIDE, TALL, 4)
    for part in (west, great_tower, fallen_side, east_tower, east):
        part(ruin)

    mossed(ruin)

    return ruin


def painted(ruin):
    solid, mossy = ~np.isnan(ruin.tone), ruin.ink == MOSSY
    out = np.zeros((*solid.shape, 4), np.uint8)
    steps = np.nan_to_num(ruin.tone).round().astype(int)
    out[..., :3] = np.where(mossy[..., None], MOSS[steps.clip(0, len(MOSS) - 1)], STONE[steps.clip(0, len(STONE) - 1)])
    out[..., 3] = np.where(solid, 255, 0)
    out[~solid] = 0

    return Image.fromarray(out)


def island():
    return painted(temple())
