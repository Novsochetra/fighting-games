"""What grows over the gallery's end pavilion (bm_scene_field_breach.py): a strangler fig sits astride its roof, stems grown
into one another over a burl, and its roots come down over the cornice and fork into the joints. The forest has the break,
and lets go of the rest only where the evening is."""
import numpy as np

from bm_art import outlined
from bm_scene_field_ferns import creeper, fern
from bm_scene_field_heaps import mossy, shown
from bm_scene_field_roots import curve, limb
from bm_scene_field_tails import rooted, tail
from bm_scene_field_tones import NEAR_LEAF, TREE_BARK

# each root as (x, y, half its width), in the zone's own columns and rows, the hindmost first
STEMS = [
    [(1151, -8, 4.6), (1150, 10, 4.8), (1147, 24, 5.4), (1149, 35, 5), (1160, 41, 3.8), (1173, 45, 3.2), (1183, 54, 2.6), (1187, 66, 2)],
    [(1137, -8, 4), (1136, 8, 4.4), (1138, 22, 5), (1136, 32, 5.6), (1127, 40, 4.8), (1114, 47, 4), (1101, 57, 3.4), (1090, 68, 2.7), (1080, 79, 2.1)],
    [(1144, -8, 5), (1143, 12, 5.4), (1143, 26, 6.6), (1145, 38, 6), (1150, 50, 4.4), (1153, 62, 3.6), (1154, 76, 2.9), (1151, 92, 2.4), (1152, 106, 1.9)],
    [(1131, 30, 3), (1122, 36, 2.8), (1111, 40, 2.4), (1103, 45, 2)],
    [(1152, 58, 2.6), (1160, 68, 2.5), (1168, 80, 2.2), (1170, 94, 1.9)],
]
# their thin ends, down to the joint each slips into
ENDS = [
    [(1080, 78, 2), (1077, 90, 1.4), (1070, 106, 1)], [(1152, 104, 1.8), (1149, 120, 1.4), (1152, 131, 1)],
    [(1170, 92, 1.8), (1173, 106, 1.4), (1171, 118, 1)], [(1187, 64, 1.8), (1190, 78, 1.2), (1188, 88, 1)],
    [(1100, 58, 1.6), (1097, 66, 1.2), (1099, 72, 1)], [(1103, 44, 1.6), (1094, 49, 1.2), (1091, 54, 1)],
    [(1154, 78, 1.6), (1159, 88, 1.2), (1158, 97, 1)],
    [(1066, 108, 1.6), (1058, 122, 1.4), (1052, 138, 1.4), (1042, 152, 1.2), (1034, 166, 1)],
]
# where a stem was cut once, and the bark swelled round it
KNOTS = ((1140, 21, 2.6), (1148, 31, 2))
SHADE = 0.94


def knotted(light, at):
    y, x = np.mgrid[0:light.shape[0], 0:light.shape[1]]
    for column, row, size in KNOTS:
        far = np.hypot((x - column + at[0]) / size, (y - row + at[1]) / (size * 1.3))
        light = np.where((far < 1.8) & ~np.isnan(light), light + np.where(y - row + at[1] < 0, 0.1, -0.14), light)
        light = np.where(far < 0.8, 0.2, light)

    return light


def fig(shape, spot):
    """Its light; NaN is air."""
    light = np.full(shape, np.nan)
    for i, way in enumerate(STEMS):
        limb(light, [(*spot(x, y), half) for x, y, half in way], 170 + i, 0.6, contrast=0.46, grain=0.17, ink=0.04, flow=True)

    return knotted(light, [-side for side in spot(0, 0)])


def ends(shape, spot):
    """Their tips: a lit pixel and a dark one, too thin for an outline of their own."""
    light = np.full(shape, np.nan)
    for way in ENDS:
        line = curve([(*spot(x, y), half) for x, y, half in way])
        tail(light, line)
        rooted(light, line)

    return light


def growth(out, stones, spot):
    """Moss on whatever looks up of `stones`, roots and creepers over the break. `spot` turns the zone's columns and rows
    into the picture's."""
    out.alpha_composite(shown(mossy(np.where(stones, 0.5, np.nan), 27, 0.5, 4), NEAR_LEAF))
    bark = fig(stones.shape, spot)
    out.alpha_composite(shown(ends(stones.shape, spot) * SHADE, TREE_BARK))
    out.alpha_composite(outlined(shown(bark * SHADE, TREE_BARK), TREE_BARK[0]))
    moss = mossy(bark, 14, 0.3, 3)
    moss[:spot(0, 36)[1]] = np.nan
    out.alpha_composite(shown(moss, NEAR_LEAF))
    green = np.full(stones.shape, np.nan)
    for x, foot, size, seed in ((1101, 41, 9, 4), (1171, 38, 9, 6), (1052, 122, 10, 3), (1063, 97, 8, 5), (1042, 148, 9, 8)):
        fern(green, *spot(x, foot), size, seed, 0.66)

    for x, top, long in ((1074, 62, 19), (1190, 90, 30), (1128, 58, 14), (1046, 136, 16)):
        creeper(green, *spot(x, top), long, x, 0.56)

    out.alpha_composite(shown(green, NEAR_LEAF))
    # against the evening a leaf is only its own dark shape
    dark = np.full(stones.shape, np.nan)
    for x, top, long in ((1093, 90, 9), (1116, 86, 17), (1122, 94, 8)):
        creeper(dark, *spot(x, top), long, x, 0.24)

    out.alpha_composite(shown(np.where(np.isnan(dark), np.nan, np.minimum(dark, 0.3)), NEAR_LEAF))

    return out
