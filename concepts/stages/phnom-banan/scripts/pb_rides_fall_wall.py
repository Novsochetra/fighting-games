"""The way down from the diggers' floor to the island of rubble, 624 x 948: the Shrine Cave's cream
limestone, its folds going teal as the light goes, roots, and the slate over the Deep.

The hero's column is `HERO`. Rows count down from the walk line of the diggers' floor: the first 48 are
behind the Shrine Cave's own ground and show in the hole; the last lies right over the Deep's first.
"""
import numpy as np

from pb_kit_cave_matter import noise
from pb_rides_matter import KIND, deep_wall, flowstone, kept, lamplight, lit, shrine_wall, slate, where
from pb_rides_shaft import band, behind, jutting, opening, overlaid, shifted, side_of, sides

SIZE = WIDE, TALL = 624, 948
HERO = 296
# the world's column on the picture's first one, as he leaves the Shrine Cave and as he lands
SHRINE_COLUMN, DEEP_COLUMN = 5424, 6108 + 60 - HERO
# the picture's column on the Deep's own first one
DEEP_LEFT = HERO - 60
SLATE = 590
LEFT = ((0, 250), (48, 246), (120, 230), (190, 212), (260, 226), (350, 196), (430, 224), (510, 206), (610, 228), (700, 202), (790, 220), (870, 230), (947, 240))
RIGHT = ((0, 342), (48, 346), (120, 360), (190, 376), (260, 352), (350, 388), (430, 360), (510, 386), (610, 364), (700, 390), (790, 372), (870, 356), (947, 328))
LEFT_JUTS = ((140, 28, 34), (300, 38, 46), (478, 34, 50), (658, 38, 44), (818, 24, 50))
RIGHT_JUTS = ((198, 34, 40), (382, 40, 50), (560, 36, 44), (738, 38, 52))
# what is left of the camp's light at the top, and what comes up from the Deep's shaft of light
LAMPS = ((300, 0, 240, 0.6),)


def edges():
    ran = np.arange(TALL) < SLATE
    left = jutting(side_of(TALL, LEFT, 161, 1, ran), LEFT_JUTS, 1)

    return left, jutting(side_of(TALL, RIGHT, 167, -1, ran), RIGHT_JUTS, -1)


def folds():
    """Big folds: he goes by fast, so there is a shelf every hand's breadth and none of it is small."""
    return kept('folds-624-948', lambda: flowstone(SIZE, 17, 27, 150))


def rock():
    beds = slate(SIZE, 311)
    lime = band(SIZE, -999, SLATE, 137, 36, 0.12)
    lime |= shifted(lime, 0, 11) & (noise(SIZE, (8, 200), 138) > 0.1) | shifted(lime, 0, 21) & (noise(SIZE, (6, 200), 139) > 0.45)
    # the folds lose their cream on the way down: mint, then the teal of the slate itself
    pale = folds()
    turn = np.arange(TALL)[:, None] / 420 + noise(SIZE, (70, 90), 143) * 0.4
    kinds = np.where(turn > 0.85, KIND['mint'], np.where((turn > 0.45) & (pale[1] == KIND['cream']), KIND['pale'], pale[1]))

    out = where(band(SIZE, 908, 9999, 131, 12), deep_wall(SIZE, (DEEP_COLUMN, -TALL)), beds)
    out = where(lime, (pale[0], kinds), out)
    cave = band(SIZE, -999, 84, 149, 10)
    tones, kinds = where(cave, shrine_wall(SIZE, (SHRINE_COLUMN, 168)), out)

    # the cave's own wall goes into shade at the foot of its screen, and the folds come out of it again
    tones -= np.interp(np.arange(TALL), (60, 84, 170), (0, 1.3, 0))[:, None]

    return overlaid(overlaid(tones, lime, 9), cave, 8), kinds, dict(lime=lime, cave=cave)


def gloom(rows):
    """The light goes with every row, and a cold one comes back over the Deep."""
    return np.interp(rows, (0, 100, 240, 420, 600, 740, 870, 948), (0.1, 0.3, 1.0, 1.7, 1.4, 0.8, 0.3, 0))


def misted(tones, kinds, open_):
    """The Deep's light in the last of the way: its mist comes up the back wall, and the stone at either
    side is lit along its edge."""
    rows = np.arange(TALL)[:, None]
    comes = np.interp(rows, (690, 800, 900, 948), (0, 1.2, 3.4, 5)) + noise(SIZE, (26, 60), 171) * 1.1
    air = open_ & (comes > 0.9)
    tones, kinds = np.where(air, np.maximum(tones * 0.45, 0.6) + comes, tones), np.where(air, KIND['mist'], kinds)
    for far, strong in ((2, 1.1), (5, 0.7), (11, 0.5)):
        beside = ~open_ & (shifted(open_, 1, far) | shifted(open_, 1, -far))
        tones = tones + beside * strong * np.interp(rows, (640, 900), (0, 1))

    return tones, kinds


def wall():
    tones, kinds, bands = rock()
    open_ = opening(SIZE, *edges())
    rows = np.arange(TALL)[:, None]
    deep = np.interp(rows, (0, 100, 340, 600, 680, 900, 948), (1.8, 1.6, 1.2, 1.2, 1.4, 1.3, 0.6))
    tones = np.where(open_, behind(tones, open_, deep), sides(tones, open_)) - gloom(rows)
    tones, kinds = misted(tones, kinds, open_)
    light = lamplight(SIZE, LAMPS)

    return lit((tones, kinds), light), dict(open=open_, light=light, **bands)
