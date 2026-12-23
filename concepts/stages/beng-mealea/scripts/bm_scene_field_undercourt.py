"""What one sees between the posts of the raiders' stage: the undercroft the end pavilion stands on, open to the
forest behind where its wall fell out. Two pillars still carry their lintel, one is broken off, and the stones that came
down lie in a slope before them, warm where the raiders' lamp reaches."""
import numpy as np

from bm_inks import LAMPLIT
from bm_kit_matter import noise, ramp
from bm_scene_field_ferns import creeper, fern
from bm_scene_field_heaps import heap, mossy, shown
from bm_scene_field_tones import HEAP_STONE, NEAR_LEAF, in_tones, picture

AT, SIZE = (1080, 128), (106, 88)
# the flame of the lamp on its cord, and how far it still warms a stone
LAMP, REACH = (1112, 161), (17, 26)
# amber on blue-green stone, not amber itself: the flame stays the warmest thing there
WARM = (LAMPLIT * 0.62 + HEAP_STONE * 0.38).round()
AIR = ramp('#54886d', '#6c9a74', '#8db081', '#afc790', '#d2dba0')
WALL = ramp('#1c3f3c', '#26504a', '#2f5f55', '#3b6e60', '#4b7f6b')
PILLAR = (0.98, 0.86, 0.74, 0.64, 0.56, 0.46, 0.36, 0.26, 0.12)
# each as (its left side, the row it stands up to, whether its capital is still on it)
PILLARS = [(1097, 142, True), (1124, 165, False), (1153, 142, True)]
SLOPE = [(1080, 184), (1096, 190), (1108, 196), (1122, 193), (1134, 200), (1146, 194), (1160, 184), (1172, 178), (1186, 170)]


def spot(x, y):
    return x - AT[0], y - AT[1]


def beyond():
    """The forest in the noon through the hole: pale air, two trunks far off in it."""
    width, tall = SIZE
    y, x = np.mgrid[0:tall, 0:width]
    row, column = y + AT[1], x + AT[0]
    light = 0.92 - np.abs(row - 164) / 46 - np.abs(column - 1138) / 90
    for middle, half in ((1119, 2.6), (1143, 3.6), (1166, 2.4)):
        light = np.where(np.abs(column - middle - np.sin(row / 9)) < half + np.clip(row - 176, 0, 30) * 0.3, light - 0.3, light)

    return in_tones(np.clip(light, 0, 1), AIR)


def wall():
    """What still stands of the back wall, course by course, each broken off where its stones ended."""
    width, tall = SIZE
    light = np.full((tall, width), np.nan)
    random = np.random.default_rng(6)
    # (top row, where the hole in it begins and ends)
    for number, (top, left, right) in enumerate(((139, 1111, 1150), (148, 1108, 1156), (157, 1112, 1152), (166, 1106, 1158), (175, 1110, 1149), (184, 1103, 1160), (193, 1100, 1164))):
        x = AT[0] - random.integers(0, 12)
        while x < AT[0] + width:
            wide = int(random.integers(11, 19))
            if x + wide * 0.6 < left or x + wide * 0.4 > right:
                start, end = max(0, x - AT[0]), min(width, x + wide - AT[0])
                tone = random.choice((0.36, 0.48, 0.6))
                light[top - AT[1]:top + 9 - AT[1], start:end] = tone
                light[top - AT[1], start:end] = min(1, tone + 0.3)
                light[top + 8 - AT[1], start:end] = 0.0
                light[top - AT[1]:top + 9 - AT[1], max(0, end - 1):end] = 0.0

            x += wide

    return light


def pillars(light):
    for left, top, capped in PILLARS:
        start, first = spot(left, top)
        for column, tone in enumerate(PILLAR):
            ragged = 0 if capped else (0, 0, 2, 3, 2, 5, 6, 4, 7)[column]
            light[first + ragged:, start + column] = tone * 0.86

        for joint in range(first + 14, SIZE[1], 15):
            light[joint, start:start + len(PILLAR)] = 0.06
            light[joint + 1, start:start + 5] = 0.9

        if capped:
            for row, wide in enumerate((3, 3, 2, 1)):
                light[first + row, start - wide:start + len(PILLAR) + wide] = (0.96, 0.6, 0.44, 0.24)[row]

    # the lintel over them, its foot under the beam of the raiders' boards
    light[spot(0, 134)[1]:spot(0, 142)[1], :] = np.array([0.1, 0.7, 0.52, 0.46, 0.44, 0.4, 0.28, 0.06])[:, None]
    for joint in (1112, 1139, 1168):
        light[spot(0, 135)[1]:spot(0, 142)[1], joint - AT[0]] = 0.06

    return light


def warmed(light):
    """Which stones the lamp reaches, whole clusters of them, and how strongly."""
    y, x = np.mgrid[0:SIZE[1], 0:SIZE[0]]
    far = np.hypot((x + AT[0] - LAMP[0]) / REACH[0], (y + AT[1] - LAMP[1] - 10) / REACH[1])

    return far + 0.24 * noise(SIZE, (7, 5), 4) < 1


def undercourt():
    out = picture(beyond(), np.ones(SIZE[::-1], bool))
    out.alpha_composite(shown(wall(), WALL))

    stones = pillars(np.full(SIZE[::-1], np.nan))
    slope = heap(*SIZE, [spot(*place) for place in SLOPE], 18)
    slope = np.where(np.isnan(slope), np.nan, slope * 0.92 + 0.04)
    whole = np.where(np.isnan(slope), stones, slope)

    hit = warmed(whole)
    out.alpha_composite(shown(np.where(hit, np.nan, whole), HEAP_STONE))
    out.alpha_composite(shown(np.where(hit, whole * 0.94, np.nan), WARM[:7]))
    out.alpha_composite(shown(mossy(slope, 15, 0.62, 4), NEAR_LEAF))

    green = np.full(SIZE[::-1], np.nan)
    for x, foot, size, seed in ((1160, 187, 12, 3), (1129, 200, 10, 7), (1103, 198, 9, 5)):
        fern(green, *spot(x, foot), size, seed, 0.56)

    for x, top, long in ((1135, 141, 17), (1149, 141, 26), (1165, 146, 13)):
        creeper(green, *spot(x, top), long, x, 0.5)

    out.alpha_composite(shown(green, NEAR_LEAF))

    return out


UNDERCOURT = {'field-undercourt': undercourt}
