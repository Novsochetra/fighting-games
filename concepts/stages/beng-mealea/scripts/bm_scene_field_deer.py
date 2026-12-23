"""A muntjac in the clearing behind the raiders' ramp, where the first shaft of the noon comes down: it browses, lifts
its head, flicks an ear and listens. It stands on a fallen stone of the quay, as far off as the thicket."""
import numpy as np

from bm_kit_matter import ramp
from bm_scene_field_ferns import fern
from bm_scene_field_heaps import mossy, shown
from bm_scene_field_roots import limb
from bm_scene_field_ruin import tumbled
from bm_scene_field_tones import MID_LEAF, WOOD_STONE

COAT = ramp('#23423a', '#46503a', '#75603c', '#a07c47', '#c9a35c', '#e8cb82', '#faeebc')
SIZE = (62, 64)
# what never moves, the far legs first: each part as (x, y, half as thick)
FAR_LEGS = [[(15, 17, 1.7), (15.6, 21, 1.1), (15.4, 26.4, 0.8)], [(24, 17, 2.2), (25.2, 21, 1.1), (24.2, 23.4, 0.9), (24.6, 26.4, 0.8)]]
NEAR_LEGS = [[(13, 17, 1.9), (12.8, 21, 1.1), (12.4, 26.4, 0.8)], [(27, 15.6, 3), (28.8, 20, 1.4), (27.4, 22.6, 1), (28, 26.4, 0.8)]]
BODY = [(12.6, 14.6, 3.7), (17, 14.4, 4), (22, 13.8, 4), (27, 14, 3.9), (29, 14.6, 3)]
# the neck and head as they are up, on the way, and down among the moss
UP = ([(13, 13.6, 3.2), (10.4, 9.4, 2.4), (9.2, 6.4, 2)], [(9.6, 5.6, 2.1), (6.6, 6.4, 1.6), (4.2, 7.4, 1)])
HALF = ([(13, 14, 3.2), (9.2, 12, 2.5), (6.6, 11.6, 2)], [(7, 11.2, 2.1), (4.4, 13, 1.6), (2.6, 15, 1)])
DOWN = ([(12.8, 15, 3.2), (9.6, 18.4, 2.5), (7.6, 21, 2)], [(8, 20.6, 2.1), (6.4, 23, 1.6), (5.6, 25.4, 1)])
# its ears from the back of the head, and the ear that turns
EARS = {'still': ((3, -4), (-0.8, -5)), 'turned': ((4.4, -2), (-0.8, -5))}
POSES = [(UP, 'still', 0), (UP, 'turned', 0), (HALF, 'still', 0), (DOWN, 'still', 0), (DOWN, 'turned', 1), (UP, 'still', 1)]


def beast(pose, ears, tail):
    neck, head = pose
    light = np.full(SIZE[::-1], np.nan)
    for i, leg in enumerate(FAR_LEGS):
        limb(light, leg, 20 + i, 0.22, contrast=0.1, grain=0)

    limb(light, BODY, 3, 0.6, contrast=0.5, grain=0.05, ink=0.12)
    for i, leg in enumerate(NEAR_LEGS):
        limb(light, leg, 30 + i, 0.5, contrast=0.3, grain=0)

    limb(light, neck, 5, 0.62, contrast=0.4, grain=0.03, ink=0.2)
    x, y, _ = head[0]
    for across, up in EARS[ears]:
        limb(light, [(x + 0.4, y - 1, 0.9), (x + across * 0.7, y + up * 0.6, 0.9), (x + across, y + up, 0.5)], 7, 0.5 if across > 0 else 0.8, contrast=0.2, grain=0)

    limb(light, head, 6, 0.62, contrast=0.36, grain=0.02)
    # the white under its tail, up when it is uneasy
    limb(light, [(31, 13, 1.1), (32 + tail, 15 - tail * 3, 1)], 8, 0.95, contrast=0, grain=0)
    light[round(y), round(x) - 2] = 0.02
    light[round(head[-1][1]), round(head[-1][0]) - 1] = 0.05

    # it stands on the upper stone, eight columns in
    return np.roll(light, 8, 1)


# what it stands on, the stones of the quay's end as they came to rest, the hindmost first: (middle, row, width, height, how
# it leans, mark). The ones under its hoofs are near level
STONES = [
    (52, 47, 18, 14, 24, ''), (20, 48, 26, 13, -4, ''), (39, 49, 22, 13, 5, 'crack'), (50, 57, 23, 13, -9, 'crack'), (22, 57, 25, 13, 13, 'band'),
    (36, 60, 17, 9, -5, ''), (34, 35.5, 29, 18, 3, 'crack'), (15, 37.5, 21, 15, -13, 'holes'), (5, 51, 15, 13, 19, ''),
]


def boulder():
    """Its perch: the last stones of the quay as they tumbled one over the other, moss on them, ferns at their foot."""
    light = tumbled(SIZE, STONES, 61)
    out = shown(light * 0.94, WOOD_STONE)
    out.alpha_composite(shown(mossy(light, 5, 0.8, 4), MID_LEAF))
    green = np.full(SIZE[::-1], np.nan)
    for x, size, seed in ((4, 11, 3), (22, 9, 8), (40, 12, 9), (56, 10, 2)):
        fern(green, x, SIZE[1] - 1, size, seed, 0.44)

    out.alpha_composite(shown(green, MID_LEAF))

    return out


def deer(pose):
    out = boulder()
    # no dark line round it: at that distance its thin legs would be nothing else
    out.alpha_composite(shown(beast(*pose), COAT))

    return out


DEER = {f'field-deer-{i}': lambda pose=pose: deer(pose) for i, pose in enumerate(POSES)}
