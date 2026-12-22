"""The Gallery's back wall: the old temple's buried foot, brick over laterite with fig roots gripping it, day coming down
the middle, the raiders' drifts dug in at its left and the wall burst by a root at its right. One screen, 384 wide, its last row on the walk line, as the two hoist rides carry it on above and below.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_east_gallery.py [name ...]
"""
import sys

import numpy as np

from sp_art import onto, palette_of, save
from sp_layers_east import OUT, Strip, cut, glowing, hazed, numbers, picture, store, toned, unpurpled
from sp_layers_east_plants import strands
from sp_ride_walls import FLAME, rooted
from sp_layers_east_walls import beam, column, footing, plain, post, shaded, wall
from sp_zone_dig_gallery import burst, crept_out, deepened_niche, pole
from sp_zone_dig_rooms import roost

SHADE = (34, 42, 46)
AMBER = (255, 176, 84)
DAY = (168, 212, 232)
NIGHT = (22, 22, 24)
ROOTS = [(40, 48, 48), (104, 106, 90), (170, 168, 138)]

# rows of the picture: the screen's top is row 32 of it, the walk line its last
WALK = 216
# the rows of a pier's stepped foot
FOOT = 27
LAMP_ROOM = ('shaft-dig-r2b', (276, 1052, 494, 1270))
NICHE = ('shaft-dig-r2b', (290, 412, 478, 598))
BASKETS = ('dig-near-r2b', (759, 476, 1117, 564))
LINTELS = ('dig-near-r2b', (270, 387, 444, 565))


def drift(width, height):
    # a raiders' drift: a timbered mouth, a second frame further in, and the lamp room at its end
    room = plain(*LAMP_ROOM)
    out = Strip(width, height, fill=NIGHT)
    out.lay(hazed(toned(wall('earth', width - 16, height - 14), 1.0, 0.7), NIGHT, 0.3), 8, height - 1)
    out.lay(room, (width - room.width) // 2, height - 5)
    for inset, light in ((13, 0.42), (0, 0.66)):
        side = toned(post(height), light)
        side = side.crop((3, 0, 13 if inset else 15, height))
        out.hang(side, inset, inset // 2).hang(side, width - inset - side.width, inset // 2)
        out.hang(toned(beam(width - 2 * inset), light), inset, inset // 2)

    out.lay(toned(beam(width), 0.6), 0, height - 1)

    return out.image


def pilaster(width, height, over):
    # a flat brick pier on a stepped laterite foot, `over` rows of it: beside the thin root its long straight edge read as
    # a cut in the light, so there only the foot is left, for the root to stand on
    out = Strip(width + 30, height)
    whole = footing(width, height, steps=3)
    kept = max(over, FOOT)
    out.lay(whole.crop((0, height - kept, whole.width, height)), 0, height - 1)

    return out.image


def wall_built(pier_rows):
    strip = Strip(384, WALK, fill=SHADE)
    strip.hang(toned(wall('brick', 384, WALK), 0.44, 0.6), 0, 0)
    strip.lay(shaded(toned(wall('laterite', 384, 74), 0.6, 0.65)), 0, WALK - 1)
    for rise, tall in ((74, 7), (81, 4)):
        strip.lay(shaded(toned(wall('stone', 384, tall), 0.55, 0.5), 2, 1), 0, WALK - rise)

    for x, over in ((94, pier_rows), (246, WALK)):
        strip.lay(toned(pilaster(26, WALK, over), 0.6, 0.6), x - 15 + 13, WALK - 1)

    strip.lay(toned(plain(*NICHE), 0.62, 0.7), 175, 106)
    strip.image = deepened_niche(strip.image)
    # to the left, on sills that are the Gallery's own ledges 48 and 96 over its floor, the raiders' lamplit drift and
    # an empty one over it; to the right nothing but the wall and what the fig has done to it
    strip.lay(drift(84, 48), 28, 168).lay(roost(56, 47), 28, 120)
    strip.hang(burst(62, 62, 9), 298, 84).hang(burst(34, 26, 14), 282, 44)

    strip.lay(toned(cut(*LINTELS), 0.55, 0.6), 34, WALK - 1)
    strip.lay(toned(cut(*BASKETS), 0.55, 0.7), 296, WALK - 1)
    strip.lay(toned(column(WALK), 0.66, 0.7), 238, WALK - 1)
    rooted(strip.image, [(0, 122, 0, 168), (3, 340, 0, 118)], 0.62)
    strip.hang(crept_out((384, WALK), (1, 178, 118, 52)), 0, 0)
    strip.hang(pole(48), 288, 98)
    for at, (x, wide, long) in enumerate(((140, 22, 110), (206, 34, 84), (300, 18, 96), (60, 20, 60))):
        strip.hang(toned(strands(wide, long, 120 + at, ROOTS), 0.8), x, 0)

    lamps = [(70, 142, 74, 46), (312, 123, 62, 48), (189, 100, 26, 18)]
    lit = glowing(hazed(strip.image, SHADE, 0.12), lamps, AMBER, 0.8, 0.1)

    lit = glowing(lit, [(178, 0, 104, 176)], DAY, 1.0, 0.36, 8)

    return picture(unpurpled(numbers(lit)))


def back_wall():
    # the tones are picked with the whole pier's warm brick in it, or the day on the wall goes grey; the flame's own are
    # too few to win a place among them
    tones = np.vstack([palette_of([wall_built(WALK)], 48 - len(FLAME)), FLAME])
    save(onto(wall_built(0), tones), f'{OUT}/gallery-wall.png')


def front():
    strip = Strip(520, 110)
    for at, (x, wide, long) in enumerate(((6, 26, 84), (40, 12, 104), (150, 16, 46), (322, 34, 70), (372, 14, 100), (440, 30, 80))):
        strip.hang(strands(wide, long, 140 + at, ROOTS, 4), x, 0)

    return store(hazed(strip.image, SHADE, 0.55), 'gallery-front', 8)


LAYERS = {'wall': back_wall, 'front': front}


if __name__ == '__main__':
    for name in sys.argv[1:] or LAYERS:
        LAYERS[name]()
