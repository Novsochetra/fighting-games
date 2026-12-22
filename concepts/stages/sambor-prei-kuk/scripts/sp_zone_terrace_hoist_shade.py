"""The shade the raiders' hoist throws on the terrace's face where it stands at the top of its ride (`hoist-opening-shaft`,
drawn under its deck by `opening` of `brickHoist`): the face's own stones, pixel for pixel, a few tones down toward teal.
It lies stone by stone: a stone is in it, half in it or out of it as a whole, so it ends at the joints and never on a
ruled line; only a slab longer than the shade is parted, on an edge a pixel or two broken. The rest of the picture is
clear, so the face goes on under the hoist to the screen's edge.
"""
import numpy as np

from sp_zone_terrace_face import LEFT, TOP, face

# the picture's left side and its width, the hoist's middle being 24 right of the zone's left side
START, WIDTH = -42, 132
DEEP, SOFT = 0.52, 0.76
TEAL = np.array([22, 48, 62])
# the face's courses from its lip down, their joints as sp_zone_terrace_face.py lays them: rows from and to, then
# each run of stones as (from, to, how deep it lies in shade)
COURSES = [
    ((176, 181), [(-8, 62, DEEP), (62, 76, DEEP), (76, 81, SOFT)]),
    ((181, 189), [(-8, 74, DEEP), (74, 82, SOFT)]),
    ((189, 194), [(-8, 25, DEEP), (25, 55, DEEP), (55, 77, DEEP), (77, 84, SOFT)]),
    ((194, 201), [(7, 15, SOFT), (16, 34, SOFT), (35, 65, DEEP), (66, 81, SOFT)]),
    ((201, 206), [(32, 60, SOFT), (60, 78, SOFT)]),
]
# how far over its line the edge of a parted slab runs, row by row
BROKEN = (0, 1, 1, 0, 2, 1, 0, 1)
PARTED = {(176, 81), (194, 81)}


def end_of(first, row, end):
    return end + BROKEN[(row - first) % len(BROKEN)] if (first, end) in PARTED else end


def hoist_shade():
    stone = face()
    out = np.zeros((stone.shape[0], WIDTH, 4), np.uint8)
    for (first, last), runs in COURSES:
        for row in range(first, last):
            for start, end, keep in runs:
                for x in range(start, end_of(first, row, end)):
                    pixel = stone[row - TOP, x - LEFT]
                    if pixel[3]:
                        shaded = np.rint(pixel[:3] * keep + TEAL * (1 - keep))
                        out[row - TOP, x - START] = (*shaded.astype(np.uint8), 255)

    return out
