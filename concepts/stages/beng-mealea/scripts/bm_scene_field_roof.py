"""The roof of leaves over the Rubble Field, dark against the gold, with windows the day falls through
and creepers that hang from it; and the few dark leaves close before the eye."""
import numpy as np
from PIL import Image

from bm_art import pieces, snapped
from bm_scene_field_ferns import creeper
from bm_scene_field_heaps import shown
from bm_scene_field_leaves import leafy
from bm_scene_field_roots import limb
from bm_scene_field_tones import ROOF_LEAF, in_tones, lightness, picture, stretched

WIDTH, HEIGHT = 1540, 216
# how far down the leaves come along the road: low between the great things, high over them
DEPTH = [
    (0, 66), (120, 58), (200, 34), (300, 26), (360, 22), (450, 40), (540, 52), (640, 46), (720, 30), (830, 18),
    (960, 16), (1080, 26), (1180, 44), (1290, 30), (1400, 46), (1540, 70),
]
CREEPERS = [(96, 60, 46), (176, 40, 38), (438, 34, 30), (556, 46, 44), (640, 42, 26), (1150, 36, 40), (1206, 38, 58), (1420, 46, 40)]


# where the day comes through: (middle, row, half its width, half its height)
WINDOWS = [(150, 30, 15, 9), (262, 12, 20, 8), (420, 22, 14, 8), (505, 34, 17, 8), (640, 20, 13, 8), (1120, 14, 18, 7),
           (1236, 26, 15, 9), (1330, 16, 12, 6), (1450, 36, 16, 9)]


def is_window(x, y):
    return any(((x - at) / wide) ** 2 + ((y - row) / tall) ** 2 < 1 for at, row, wide, tall in WINDOWS)


def hanging(random):
    """Boughs of dark leaves that come down in lobes, ragged at their ends."""
    xs, depths = zip(*DEPTH)
    spots = []
    for x in np.arange(-6, WIDTH + 6, 3.4):
        lobe = 0.72 + 0.3 * np.sin(x / 13.7) * np.sin(x / 31 + 1) + random.uniform(-0.1, 0.14)
        depth = np.interp(x, xs, depths) * lobe
        for y in np.arange(depth, -8, -6):
            up = 1 - y / max(depth, 1)
            tone = 0.12 + 0.26 * up + random.uniform(-0.05, 0.12)
            spots.append((x + random.uniform(-4, 4), y + random.uniform(-3, 3), random.uniform(4, 7.5), tone))

    return [spot for spot in spots if not is_window(spot[0], spot[1])]


def sprays(random):
    """Where the sun gets at the leaves: a handful of small clumps together, on a bough's upper left."""
    xs, depths = zip(*DEPTH)
    out = []
    for x in np.arange(4, WIDTH, 38):
        middle, row = x + random.uniform(-12, 12), np.interp(x, xs, depths) * random.uniform(0.3, 0.8)
        for _ in range(random.integers(4, 9)):
            along = random.uniform(-15, 15)
            out.append((middle + along, row + along * 0.3 + random.uniform(-4, 4), random.uniform(2.6, 5), random.uniform(0.46, 0.7)))

    return [spot for spot in out if not is_window(spot[0], spot[1])]


def roof():
    random = np.random.default_rng(77)
    spots = sorted(hanging(random), key=lambda spot: -spot[1] + random.uniform(-9, 9))
    light = leafy(WIDTH, HEIGHT, [*spots, *sprays(random)], 78, contrast=0.16)
    hung = np.full_like(light, np.nan)
    for i, (x, top, long) in enumerate(CREEPERS):
        creeper(hung, x, top - 12, long + 12, 90 + i, 0.42)

    light = np.where(np.isnan(light), hung, light)

    return picture(in_tones(np.nan_to_num(light), ROOF_LEAF), ~np.isnan(light))


# the forest ends over the end wall of the gallery, where the evening of the roofs begins behind it: one last
# bough goes on past that line, low over it and thin at its tips
BOUGH = (150, 64)
REACH = [(0, 6), (14, 18), (34, 27), (52, 30), (72, 34), (88, 30), (104, 21), (118, 17), (132, 9), (146, 0)]
TIPS = [(138, 12, 3.2, 0.3), (143, 7, 2.6, 0.44), (127, 19, 3.4, 0.24), (96, 30, 3, 0.2)]


def last_bough():
    random = np.random.default_rng(41)
    xs, depths = zip(*REACH)
    spots = []
    for x in np.arange(2, REACH[-1][0], 3):
        depth = np.interp(x, xs, depths) * (0.8 + 0.24 * np.sin(x / 7.3) + random.uniform(-0.08, 0.1))
        for y in np.arange(depth, -8, -5):
            up = 1 - y / max(depth, 1)
            spots.append((x + random.uniform(-2, 2), y + random.uniform(-2, 2), random.uniform(3, 6), 0.12 + 0.3 * up + random.uniform(-0.05, 0.1)))

    spots.sort(key=lambda spot: -spot[1] + random.uniform(-6, 6))
    lit = [(x, np.interp(x, xs, depths) * share, random.uniform(2.4, 4), random.uniform(0.5, 0.7))
           for x, share in [(20, 0.5), (26, 0.7), (58, 0.5), (64, 0.66), (70, 0.6), (98, 0.5), (105, 0.72), (111, 0.6), (124, 0.5)]]
    light = leafy(*BOUGH, [*spots, *TIPS, *lit], 42, contrast=0.16)
    hung = np.full_like(light, np.nan)
    creeper(hung, 82, 18, 40, 43, 0.42)
    light = np.where(np.isnan(light), hung, light)

    return picture(in_tones(np.nan_to_num(light), ROOF_LEAF), ~np.isnan(light))


NEAR_WIDTH = 1440
# the painting's pieces: its fern, and what hangs from its upper edge
FERN = (30, 53, 100, 96)
FERNS = [(30, 1), (92, 1), (470, -1), (560, 1), (846, 1)]
# roots that found no ground: each of its own thickness, bent its own way, as (x, y, half its width)
ROOTS = [
    [(1126, -6, 2.8), (1124, 12, 2.6), (1129, 28, 2), (1126, 42, 1.4), (1128, 52, 0.8)],
    [(1137, -6, 1.8), (1140, 10, 1.6), (1137, 22, 1.2), (1139, 31, 0.8)],
    [(1125, 14, 1.4), (1118, 24, 1.2), (1119, 36, 0.8)],
]
SPRAYS = [(0, 20), (3, 190), (0, 540), (4, 610), (3, 905), (0, 1180), (3, 1350)]


def dark(pixels, most=0.62, thread=0.82):
    """Close to the eye all is in shade, but for a thread of light along its upper left."""
    light = stretched(lightness(pixels), 8, 205)
    light = np.where(light > 0.8, thread, light * most)

    return picture(in_tones(light, ROOF_LEAF), pixels[..., 3] > 0)


def near():
    """Ferns at the foot of the screen, with wide gaps between them, none as high as the lowest floor he walks on."""
    cut = np.asarray(snapped('field-front').crop(FERN)).copy()
    red, green, blue = np.moveaxis(cut[..., :3].astype(int), -1, 0)
    cut[~((green > red + 8) & (green > blue + 4))] = 0
    one = dark(cut, 0.5, 0.68)
    out = Image.new('RGBA', (NEAR_WIDTH, HEIGHT))
    for x, turn in FERNS:
        out.alpha_composite(one if turn > 0 else one.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (x, HEIGHT - one.height + 27))

    return out


def hanging_near():
    """Sprays, a liana and a few roots that hang into the picture from over it, dark and close."""
    found = [piece for _, piece in pieces(snapped('field-canopy'))]
    out = Image.new('RGBA', (NEAR_WIDTH, HEIGHT))
    for number, x in SPRAYS:
        out.alpha_composite(dark(np.asarray(found[number])), (x, 0))

    light = np.full((HEIGHT, NEAR_WIDTH), np.nan)
    for i, way in enumerate(ROOTS):
        limb(light, way, 50 + i, 0.3, contrast=0.3, grain=0.05)

    out.alpha_composite(shown(np.clip(light, 0, 0.62), ROOF_LEAF))

    return out
