"""The giants he walks among: three painted silk-cotton trees whose trunks go up out of the picture, in
the pale bark of the middle distance, a hedge at their feet. Cut out of field-near-r2b, field-near and
field-back along their own edges."""
import numpy as np
from PIL import Image

from bm_art import snapped
from bm_scene_field_ferns import creeper
from bm_scene_field_grown import grown
from bm_scene_field_leaves import bank
from bm_scene_field_rebark import rebarked
from bm_scene_field_robed import robed
from bm_scene_field_tones import GIANT, MID_LEAF, in_tones, lightness, picture, stretched

WIDTH, HEIGHT = 896, 216

# each edge as (row, column) down the trunk; `upward`: the rows its top is grown from
TREES = {
    'old': dict(
        source=('field-near-r2b', False), light=(24, 205), upward=(4, 60),
        left=[(0, 373), (42, 371), (70, 370), (100, 369), (110, 367), (125, 366), (138, 364), (145, 362), (150, 360),
              (157, 357), (160, 353), (165, 344), (170, 338), (173, 336), (183, 335)],
        right=[(0, 399), (28, 401), (74, 403), (95, 405), (118, 406), (127, 408), (140, 410), (150, 414), (156, 417),
               (165, 422), (172, 427), (180, 431), (183, 431)],
    ),
    'broad': dict(
        source=('field-near', True), light=(40, 225), upward=(63, 100),
        left=[(62, 362), (80, 361), (100, 361), (105, 360), (115, 359), (130, 358), (140, 355), (148, 353), (155, 349),
              (163, 345), (168, 348), (178, 352)],
        right=[(62, 384), (95, 385), (110, 387), (120, 388), (135, 390), (142, 393), (150, 397), (158, 403), (161, 406),
               (170, 404), (178, 400)],
    ),
    'straight': dict(
        source=('field-back', False), light=(50, 205), upward=(44, 84),
        left=[(44, 125), (80, 125), (95, 124), (108, 122), (115, 120), (122, 117), (128, 112), (133, 104)],
        right=[(44, 139), (60, 139), (85, 140), (100, 142), (110, 144), (118, 147), (125, 152), (130, 159), (133, 163)],
    ),
}


def grown_up(pixels, solid, first, rows, tall):
    """The trunk as tall as is asked: its own rows there and back again over its top."""
    start, end = rows
    spare = np.concatenate([np.arange(start, end), np.arange(end, start, -1)])
    missing = tall - (len(pixels) - first)
    up = spare[np.arange(missing) % len(spare)][::-1] if missing > 0 else []
    keep = np.concatenate([np.asarray(up, int), np.arange(first, len(pixels))])[-tall:]

    return pixels[keep], solid[keep]


# how many rows over its foot each painting is taken over by a stem of its own
OWN = {'old': 86, 'broad': 70, 'straight': 54}


def tree(name, tall, seed=5, knots=1):
    """Its light, 0 to 1, `tall` rows from the screen's top to its foot; NaN is clear."""
    light = painted_tree(name, tall)

    return rebarked(light, seed, tall - OWN[name], knots)


def painted_tree(name, tall):
    spec = TREES[name]
    source, keyed = spec['source']
    whole = np.asarray(snapped(source, keyed=keyed).convert('RGBA'))
    foot = max(spec['left'][-1][0], spec['right'][-1][0])
    whole = whole[:foot + 1]
    rows = np.arange(len(whole))
    edge = lambda side: np.interp(rows, *zip(*spec[side])).round()[:, None]
    column = np.arange(whole.shape[1])[None]
    solid = (column >= edge('left')) & (column <= edge('right')) & (whole[..., 3] > 0)
    light = stretched(lightness(whole), *spec['light'])
    light, solid = grown_up(light, solid, spec['left'][0][0], spec['upward'], tall)
    light = np.where(solid, light, np.nan)
    used = np.flatnonzero(solid.any(0))

    return light[:, used[0]:used[-1] + 1]


# the ones before the gallery's end stand in the deep shade of the leaves, so its evening door is the light there; on the
# first of them one shaft breaks (bm_scene_field_robed.py)
ROBED, SHADED = 560, {668: 0.86}
# (which, its middle, the row of its foot, how much of its light the haze leaves it, its bark's seed, its knots, how it grew)
STAND = [
    ('straight', 40, 184, 0.8, 3, 0, dict(lean=7, bow=-3, narrow=0.8)),
    ('old', 150, 184, 0.94, 17, 1, dict(lean=-5, bow=2, narrow=0.9, burls=[(1, 66, 4)])),
    ('straight', 262, 182, 0.78, 14, 1, dict(lean=-10, bow=5, narrow=0.76, burls=[(-1, 104, 3)])),
    ('broad', 366, 182, 1.0, 17, 1, dict(lean=6, bow=-3, narrow=0.86, ways=[[(0.7, -4, 1.6), (0.1, 60, 1.8), (0.6, 118, 1.6), (0.2, 168, 1)]])),
    ('straight', 452, 180, 0.78, 23, 0, dict(lean=12, bow=4, narrow=0.82)),
    ('old', 560, 182, 0.9, 41, 0, dict(lean=-7, bow=3, narrow=0.88)),
    ('broad', 668, 182, 0.95, 5, 1, dict(lean=-8, bow=-3, narrow=0.84, burls=[(1, 58, 3.6)])),
    ('straight', 742, 184, 0.8, 31, 2, dict(lean=5, bow=-6, narrow=0.74, burls=[(1, 82, 3)])),
    ('old', 842, 184, 1.0, 5, 2, dict(lean=8, bow=-2, narrow=0.9)),
]
# creepers down the stems: (x, the row it hangs from, how long)
CREEPERS = [
    (141, 0, 92), (147, 0, 58), (164, 0, 74), (358, 0, 66), (374, 0, 104), (548, 0, 50), (577, 0, 118), (572, 0, 70),
    (660, 0, 84), (850, 0, 60), (856, 0, 96), (844, 0, 44),
]


def planted(out, stem, middle):
    """Its foot's middle at a column of the plane; the room left beside it may reach past that."""
    left = middle - stem.width // 2
    out.alpha_composite(stem, (max(0, left), 0), (max(0, -left), 0))


def giants():
    out = Image.new('RGBA', (WIDTH, HEIGHT))
    for name, middle, foot, share, seed, knots, grew in sorted(STAND, key=lambda each: each[3]):
        light = grown(tree(name, foot, seed, knots), seed, **grew)
        toned = (np.nan_to_num(light) * 0.94 * share + (1 - share) * 0.62) * SHADED.get(middle, 1)
        stem = robed(light, toned) if middle == ROBED else picture(in_tones(toned, GIANT), ~np.isnan(light))
        planted(out, stem, middle)

    green = np.full((HEIGHT, WIDTH), np.nan)
    for x, top, long in CREEPERS:
        creeper(green, x, top, long, x, 0.42)

    out.alpha_composite(picture(in_tones(np.nan_to_num(green), MID_LEAF), ~np.isnan(green)))
    tops = [(0, 168), (70, 176), (150, 180), (215, 170), (290, 172), (366, 180), (430, 170), (505, 164), (560, 178),
            (620, 170), (700, 178), (790, 168), (896, 176)]
    hedge = bank(WIDTH, HEIGHT, tops, 23, radius=(4, 8), light=(0.15, 0.78))
    out.alpha_composite(picture(in_tones(np.nan_to_num(hedge), MID_LEAF), ~np.isnan(hedge)))

    return out
