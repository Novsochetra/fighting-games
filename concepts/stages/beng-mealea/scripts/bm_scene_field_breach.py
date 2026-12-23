"""Where the road leaves the forest: the end pavilion of the gallery, one side of it fallen in steps, its corbelled
door still whole. Through the door one sees out of the forest: the evening of the roofs he is going to
(bm_scene_field_evening.py). It is the one amber light on the screen, as the lone door at the zone's start was its
gold one."""
import numpy as np
from scipy import ndimage

from bm_art import onto, palette_of
from bm_kit_matter import noise, ramp
from bm_props_finials import ONE_LEAF, bud
from bm_props_matter import blank, lay, outlined, put
from bm_props_parts import patched, petals, shaded
from bm_props_shapes import crack, stone
from bm_props_worn import chipped, stained
from bm_scene_field_arch import dressed, loose, opened, reveal
from bm_scene_field_evening import evening
from bm_scene_field_heaps import shown
from bm_scene_field_overgrowth import growth
from bm_scene_field_tones import NEAR_LEAF

# the picture's upper left corner in the zone; below, all is written in the zone's own columns and rows
AT, SIZE = (1026, 0), (180, 172)
RIGHT = 1196
# its stones from the ground up, each course as (its top row, how tall, where it was broken off); the door is cut out of them
# (bm_scene_field_arch.py)
COURSES = [
    (158, 13, 1034), (146, 13, 1040), (133, 14, 1045), (121, 13, 1050), (108, 14, 1057), (99, 10, 1061), (90, 10, 1064), (82, 9, 1066),
    (74, 9, 1069), (65, 10, 1071),
]
# over them the cornice, a band of petals between two lips, and the roof's stones
BAND, LIP = (55, 1074), (51, 1070)
ROOF = [(40, 12, 1096, 1200)]
RIDGE = (35, 1104, 1194)
FINIALS = [(1114, 36, 0.6), (1165, 36, 0.5), (1181, 36, 0.66)]
SUN = ramp('#2f3f34', '#5b5a3a', '#8c7a42', '#bb974c', '#dfb75e', '#f6d47f', '#fdeaa8', '#fff8d2')
SHADE = ramp('#15302f', '#1d4240', '#28534d', '#38665a', '#4f7b65', '#6d9070', '#93a77a', '#bdbf88')


def spot(x, y):
    return x - AT[0], y - AT[1]


def courses(out):
    random = np.random.default_rng(12)
    for number, (top, tall, start) in enumerate(COURSES):
        # under the walk line it is open to its undercroft (bm_scene_field_undercourt.py)
        end = 1090 if top > 140 else RIGHT
        # what the stones' rounded corners leave open is the dark of their joints
        put(out, np.zeros((tall - 1, end - start - 2)), 'stone', *spot(start + 1, top + 1))
        x = start
        while x < end:
            wide = int(random.integers(13, 25))
            wide = wide if end - x - wide > 9 else end - x
            face = stone(wide + 1, tall + 1, number * 17 + x, base=0.55 + random.uniform(-0.06, 0.06), wear=1, rough=0.15)
            put(out, face, 'odd_stone' if random.random() < 0.18 else 'stone', *spot(x, top))
            x += wide

    for x, top, long in ((1070, 99, 14), (1062, 136, 9), (1141, 84, 12), (1160, 100, 16)):
        crack(out.light, spot(x, top), long, x)

    return out


def doorway(out):
    """The door: its stones dressed to it, then nothing where its air is."""
    dressed(out.light, AT)
    out.light[opened(SIZE, AT)] = np.nan

    return out


def cornice(out):
    top, left = BAND
    lay(out, petals(RIGHT + 4 - left, 5), *spot(left, top))
    top, left = LIP
    x = left
    while x < RIGHT + 6:
        wide = min(31, RIGHT + 6 - x)
        put(out, stone(wide + 1, 6, x, base=0.64, wear=0), 'stone', *spot(x, top))
        x += wide

    shaded(out, (LIP[1] - AT[0], BAND[0] - AT[1], RIGHT + 6 - AT[0], BAND[0] + 2 - AT[1]), 0.3)

    return out


def roof(out):
    """Its stones are carved as tiles: a round rib and a gutter in turn, their rounded ends along the eave."""
    for number, (top, tall, left, right) in enumerate(ROOF):
        rows = np.arange(tall)[:, None]
        column = np.arange(right - left)[None]
        rib = np.array([0.34, 0.6, 0.86, 0.74, 0.58, 0.44])[(column + number * 3) % 6]
        light = np.repeat(rib, tall, 0) - rows / tall * 0.16
        light[-1] = np.where((column[0] + number * 3) % 6 == 0, np.nan, 0.0)
        light[-3:-1] = np.where(rib > 0.5, 0.92, 0.2)
        light[0] = 0.12
        put(out, light, 'stone', *spot(left, top))
        for joint in range(left + 19 + number * 11, right - 8, 34):
            out.light[top - AT[1]:top + tall - AT[1], joint - AT[0]] = 0.08

    top, left, right = RIDGE
    put(out, stone(right - left, 6, 91, base=0.6, wear=1), 'stone', *spot(left, top))
    for x, foot, scale in FINIALS:
        bud(out, spot(x, foot), ONE_LEAF, scale, 0, x)

    # the one at the break still stands, over the drop
    return bud(out, spot(1081, 52), ONE_LEAF, 0.9, 0, 7)


def spout(out):
    """The mouth of the roof's gutter: a plain square stone with a hollow in it, over the basin (bm_scene_field_basin)."""
    face = stone(13, 9, 44, base=0.62, wear=0)
    face[4:8, 4:9] = np.array([0.02, 0.06, 0.12, 0.12])[:, None]
    face[7, 4:9] = 0.8

    return put(out, face, 'odd_stone', *spot(1135, 73))


def in_the_sun():
    """The late light: a slant over what is broken, broken itself by leaves. The door's own stones stand in the shade,
    dark against the evening in it."""
    y, x = np.mgrid[0:SIZE[1], 0:SIZE[0]]
    across = (x + AT[0]) - np.interp(y + AT[1], (16, 50, 66, 90, 120, 160), (1092, 1092, 1080, 1062, 1048, 1036))
    leaves = noise(SIZE, (12, 8), 5) + 0.6 * noise(SIZE, (4, 3), 6)

    return across < 6 + leaves * 7


def breach():
    drawing = doorway(courses(blank(*SIZE)))
    roof(cornice(spout(drawing)))
    chipped(drawing, (*spot(1070, 53), 5), (*spot(1068, 82), 4), (*spot(1096, 41), 7), (*spot(1050, 124), 5), (*spot(1057, 110), 4), seed=4)
    for x, top, long, seed in ((1139, 84, 30, 2), (1143, 84, 24, 5), (1178, 68, 30, 7), (1186, 90, 24, 3)):
        stained(drawing, *spot(x, top), long, seed)

    patched(drawing, 31, 15, size=3)
    outlined(drawing)
    solid, moss = ~np.isnan(drawing.light), drawing.ink == 'moss'
    light = np.clip(np.nan_to_num(drawing.light), 0, 1)
    sun = in_the_sun() | reveal(SIZE, AT)
    out = evening(SIZE, AT, ndimage.binary_dilation(opened(SIZE, AT)) & ~solid)
    for where, tones in (
        (solid & ~moss & ~sun, SHADE), (solid & ~moss & sun, SUN), (solid & moss, NEAR_LEAF),
    ):
        out.alpha_composite(shown(np.where(where, light * (0.9 if tones is SHADE else 1), np.nan), tones))

    out.alpha_composite(shown(loose(SIZE, AT) * 0.8, SHADE))

    return onto(growth(out, solid, spot), palette_of([out], 46))


BREACH = {'field-breach': breach}
