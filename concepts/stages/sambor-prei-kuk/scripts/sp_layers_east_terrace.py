"""The Lion Terrace's scenery: white noon over the forest he came through. Treetops at eye level with
the towers he passed standing out of them, the terrace's own wall, and the great sanctuary with its
stair behind the fight. One screen, so every strip only has to fill the view and its shakes.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_east_terrace.py [name ...]
"""
import sys

import numpy as np

from sp_layers_east import VIEW, Strip, cut, folded, glowing, hazed, picture, store, sunlit, toned
from sp_layers_east_plants import bush
from sp_zone_terrace_clouds import banded, skyline
from sp_zone_terrace_far import bushed, footed, leaves_only
from sp_zone_terrace_layers import CUMULUS, EVENING, depth, pruned, roots, shaded_tower, shaded_wall, without_indigo
from sp_zone_terrace_niches import fallen


HAZE = (206, 226, 228)
NOON = (255, 246, 214)
SKY = [(150, 200, 220), (170, 212, 226), (190, 222, 231), (208, 231, 235), (224, 238, 238), (236, 243, 238)]
EVEN = [(168, 200, 208), (190, 212, 210), (214, 222, 206), (234, 228, 200), (244, 232, 196), (248, 236, 204)]

SANCTUARY = ('sanctuary-b', (127, 42, 898, 961))
OCTAGON = ('tower-octagon', (158, 31, 866, 985))
BOUND = ('moat-mid', (1218, 114, 1568, 672))
TWINS = ('moat-mid', (0, 228, 350, 672))
CROWNED = ('moat-mid', (340, 228, 535, 672))
PALMS = ('moat-mid', (996, 221, 1270, 672))
BROAD = ('terrace-mid', (629, 126, 1100, 458))
COPING = ('terrace-mid', (0, 367, 410, 460))
SMALL = ('terrace-mid', (498, 243, 621, 458))


def sky(name, tones, light, clouds=CUMULUS):
    painted = banded(tones, 504, VIEW)
    skyline(painted, clouds, light)

    return store(picture(np.dstack([painted, np.full((VIEW, 504), 255.0)])), name, 32)


def far():
    # the forest from above, the nearest crowns clearest, and three towers he has walked under
    strip = Strip(504)
    for x, piece, foot, share, flip in (
        (-30, TWINS, 204, 0.6, False), (62, OCTAGON, 192, 0.42, False), (128, CROWNED, 206, 0.6, True), (222, BOUND, 208, 0.42, False),
        (330, TWINS, 206, 0.6, True), (420, PALMS, 212, 0.5, False),
    ):
        tower = cut(*piece, 0.5) if piece is OCTAGON else cut(*piece)
        strip.lay(hazed(toned(tower, 1.0, 0.8), HAZE, share), x, foot, flip)

    for foot, share, light, step, shift in ((196, 0.62, 1.0, 74, 0), (212, 0.46, 0.95, 92, 40), (226, 0.3, 0.9, 110, 10)):
        for at, x in enumerate(range(-60 + shift, 504, step)):
            leaves = sunlit(toned(leaves_only(bush(at % 3), at % 3), light, 0.75), NOON, 0.3, 120)
            strip.lay(hazed(leaves, HAZE, share), x, foot + (at * 5) % 7, flip=at % 2 == 1)

        if foot == 196:
            strip.image = bushed(footed(strip.image))

    return store(fig_cleared(strip.image), 'terrace-far', 47)


def fig_cleared(image):
    # the far fig's trunk clear of the tower behind it, its roots in bunches, not a row of drips
    values = np.asarray(image).copy()
    shaded_tower(values, (240, 86, 292, 136))
    pruned(values, (236, 83, 330, 104))
    roots(values, [(262, 80, 20, 1.2), (296, 80, 16, -1.0), (314, 79, 9, -0.6)])

    return picture(values.astype(float))


def mid():
    # the court's own edge: its coped wall broken by a stair's cheeks, trees close behind it
    strip = Strip(504)
    broad = sunlit(toned(cut(*BROAD), 0.95, 0.8), NOON, 0.25, 120)
    for x, piece, foot, flip in ((-92, broad, 180, False), (300, broad, 184, True)):
        strip.lay(hazed(piece, HAZE, 0.2), x, foot, flip)

    strip.lay(hazed(toned(cut(*SMALL), 0.95, 0.75), HAZE, 0.2), 30, 178)
    coping = hazed(toned(cut(*COPING), 0.9, 0.62), HAZE, 0.18)
    for at, x in enumerate(range(-20, 504, coping.width)):
        strip.lay(coping, x, 188, flip=at % 2 == 1)

    return store(strip.image, 'terrace-mid', 40)


# the sanctuary's door, then its windows and niches, as boxes of the strip (left, top, right, bottom)
SANCTUARY_HOLES = [
    (182, 118, 202, 156), (187, 65, 199, 80), (188, 40, 198, 52), (188, 27, 197, 37), (160, 41, 169, 52),
    (215, 41, 224, 52), (151, 67, 160, 82), (224, 67, 233, 82), (155, 127, 165, 146), (219, 127, 228, 146),
]


def base():
    # the sanctuary's moulded plinth, carried on to both sides as the terrace's back edge
    strip = Strip(504)
    great = sunlit(toned(cut(*SANCTUARY, 0.6), 0.96, 0.86), NOON, 0.18, 140)
    great = glowing(great, [(78, 146, 18, 34)], (255, 180, 90), 0.3, 0.4)
    plinth = great.crop((4, 150, 50, great.height))
    for at, x in enumerate(range(-8, 504, plinth.width)):
        strip.lay(plinth, x, 196, flip=at % 2 == 1)

    strip.lay(great, 192 - great.width // 2, 194)
    values = np.asarray(hazed(strip.image, HAZE, 0.04)).copy()
    without_indigo(values)
    shaded_wall(values)
    depth(values, SANCTUARY_HOLES)
    # the bricks are laid in the strip's own few tones, so they come after those are found
    few = folded(picture(values.astype(float)), 40)

    return store(fallen(few), 'sanctuary', 40)


FRONT = {
    'grass': ('terrace-front', (676, 593, 778, 672)), 'slabs': ('terrace-front', (1178, 592, 1553, 672)),
}


def front():
    strip = Strip(520, 26)
    for x, name, foot, flip in (
        (-8, 'slabs', 32, False), (26, 'grass', 28, False), (112, 'grass', 31, True), (268, 'grass', 30, False),
        (303, 'grass', 27, True), (338, 'grass', 29, True), (352, 'slabs', 33, True), (420, 'grass', 28, False),
    ):
        strip.lay(toned(cut(*FRONT[name]), 0.62, 0.6), x, foot, flip)

    return store(hazed(strip.image, (52, 78, 84), 0.4), 'terrace-front', 12)


LAYERS = {
    'sky': lambda: sky('back-noon', SKY, (250, 250, 244)),
    'calm': lambda: sky('back-calm', EVEN, (252, 240, 214), EVENING),
    'far': far, 'mid': mid, 'base': base, 'front': front,
}


if __name__ == '__main__':
    for name in sys.argv[1:] or LAYERS:
        LAYERS[name]()
