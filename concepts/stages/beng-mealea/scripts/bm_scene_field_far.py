"""The far plane of the Rubble Field: the fallen galleries he is going to, their roofs under the feet of
great trees and the raiders' crane behind them, blue-green with distance. After field-far, with its black
forest cut away so the gold air stands behind the crowns, and turned about, as its light fell from the right."""
import numpy as np
from PIL import Image

from bm_art import snapped, without_specks
from bm_kit_matter import ramp
from bm_scene_field_crown import boughs, leaves
from bm_scene_field_heaps import shown
from bm_scene_field_leaves import bank
from bm_scene_field_tones import DIM_LEAF, DIM_STONE, DIM_WOOD, in_tones, lightness, picture, stretched

WIDTH, HEIGHT = 604, 216
# the raiders' crane, so far off that it is only its own shape in the gold air: (from, to, how thick, which tone)
TIMBER = ramp('#8fb088', '#a9c089', '#c3d089')
CRANE = [
    ((224, 114), (242, 118), 1, 1), ((250, 158), (241, 118), 1, 1), ((235, 160), (241, 134), 2, 0),
    ((241, 112), (241, 164), 3, 0), ((243, 152), (223, 112), 3, 1), ((223, 112), (223, 128), 1, 0),
    *(((219, row), (227, row), 1, 1 if row == 128 else 0) for row in range(128, 134)),
]
# where the painting had it, in the painting's columns: all of that goes, and shrubs have grown over the gallery's end
WAS = (338, 104, 392, 182)
SHRUBS = [(228, 172, 19, 12), (252, 164, 18, 15), (268, 174, 11, 10), (240, 180, 26, 6)]
# the roots of each tree on the roofs and what its trunk begins as: (left, top, right, bottom). Over `STEM_FROM` it is drawn anew
TRUNKS = [(38, 110, 104, 182), (138, 110, 170, 140), (184, 110, 222, 182), (270, 110, 338, 182), (444, 110, 482, 158)]
STEM_FROM = 122
HOUSES = [(0, 133, 102, 182), (128, 133, 232, 182), (271, 133, 385, 182), (400, 133, 504, 182)]
WINDOWS = (160, 179)
RUBBLE = 181


def inside(shape, boxes):
    mask = np.zeros(shape, bool)
    for left, top, right, bottom in boxes:
        mask[top:bottom, left:right] = True

    return mask


def cut(source):
    """The strip in its own light, 504 wide, and which ink each pixel is in."""
    rgb, solid = source[..., :3].astype(float), source[..., 3] > 0
    light = lightness(rgb)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    rows = np.arange(HEIGHT)[:, None]
    bark = inside(solid.shape, TRUNKS) & (red > green - 1) & (light > 46)
    window = (light < 40) & (rows > WINDOWS[0]) & (rows < WINDOWS[1])
    # a black wood shows between the houses and over their ridges
    house = inside(solid.shape, HOUSES) & (((blue > green - 14) & (light > 44)) | (light > 95) | window)
    stone = (house | (rows > RUBBLE) | ((rows > 175) & (blue > green - 6) & (light > 44))) & solid
    kept = ~inside(solid.shape, [WAS])

    return light, bark & kept, stone & ~bark & kept


# each tree's crown as the masses of its leaves, the hindmost first: (x, y, half its width, half its height), in the
# finished strip's columns. Every one of them is a tree of its own
CROWNS = [
    [(20, 30, 34, 14), (52, 22, 26, 12), (2, 46, 22, 9), (32, 45, 16, 6), (66, 40, 20, 8)],
    [(142, 62, 30, 9), (128, 50, 20, 10), (160, 48, 18, 9), (146, 40, 16, 8), (176, 66, 13, 5)],
    [(300, 34, 46, 15), (270, 46, 22, 8), (336, 22, 26, 13), (296, 14, 34, 12), (346, 48, 17, 7)],
    [(398, 58, 17, 13), (402, 38, 21, 13), (392, 22, 15, 10), (418, 66, 12, 6)],
    [(454, 84, 24, 7), (442, 76, 15, 7), (470, 74, 17, 7)],
    [(530, 34, 32, 12), (536, 46, 16, 7), (560, 46, 24, 9), (506, 48, 18, 8), (536, 18, 24, 11), (584, 36, 18, 10)],
]
# what holds each of them up, over the painting's roots into its leaves: (x, y, half its width). Hardly any has a bough under
# its crown, and that is bent and forks
STEMS = [
    [[(27, 139, 7), (26, 112, 5.4), (27, 84, 5), (29, 60, 4.4), (31, 40, 3)], [(27, 91, 3.2), (34, 78, 2.8), (45, 72, 2.4), (54, 62, 1.8), (58, 53, 1)],
     [(46, 71, 1.5), (58, 71, 1)]],
    [[(141, 137, 4.4), (142, 110, 3.2), (142, 84, 3), (140, 60, 2.2)]],
    [[(302, 140, 9), (303, 112, 7), (303, 84, 6), (303, 60, 5), (306, 34, 3.6)], [(304, 90, 3.6), (314, 76, 3), (328, 70, 2.4), (340, 60, 1.8), (346, 51, 1)],
     [(329, 70, 1.5), (342, 72, 1)]],
    [[(400, 138, 5), (401, 112, 4.2), (400, 88, 4), (401, 62, 3.6), (401, 40, 2.4)], [(400, 94, 2), (408, 84, 1.5), (415, 77, 1)]],
    [[(451, 144, 3), (451, 118, 3), (453, 92, 2.6), (454, 80, 2)]],
    [[(530, 139, 7), (530, 112, 5.6), (531, 84, 5), (532, 58, 4.4), (533, 46, 3)], [(530, 94, 3.2), (521, 81, 2.8), (511, 75, 2.2), (503, 66, 1.6), (499, 58, 1)],
     [(511, 75, 1.4), (500, 77, 0.9)]],
]
# and the leaves each of those ends in, before the bough: as the masses of a crown are
TIPS = [
    [(58, 53, 11, 5), (61, 71, 7, 3.6)], [], [(347, 54, 12, 5), (345, 72, 7, 3.6)], [(417, 76, 8, 4)], [], [(498, 60, 11, 5), (497, 77, 6, 3.4)],
]


def stems():
    """The trunks and their boughs, down behind the painted roots."""
    out = Image.new('RGBA', (WIDTH, HEIGHT))
    for number, ways in enumerate(STEMS):
        out.alpha_composite(shown(boughs((WIDTH, HEIGHT), ways, 200 + number * 9), DIM_WOOD))

    return out


def crowns():
    """Drawn clump by clump, so none is cut and none comes twice."""
    size = (WIDTH, HEIGHT)
    out = Image.new('RGBA', size)
    for number, (masses, tips) in enumerate(zip(CROWNS, TIPS)):
        crown = leaves(size, masses, [], 300 + number, day=0.52, distant=True)
        out.alpha_composite(shown(crown, DIM_LEAF))
        out.alpha_composite(shown(leaves(size, tips, [], 340 + number, day=0.58, distant=True), DIM_LEAF))

    return out


def crane_far():
    drawing = np.full((HEIGHT, WIDTH), np.nan)
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    for (left, top), (right, foot), thick, tone in CRANE:
        long = np.hypot(right - left, foot - top)
        along = np.clip(((x - left) * (right - left) + (y - top) * (foot - top)) / long ** 2, 0, 1)
        away = np.hypot(x - left - along * (right - left), y - top - along * (foot - top))
        drawing[away < thick / 2 + 0.1] = tone
        # the light is on its left
        drawing[(away < thick / 2 + 0.1) & (np.roll(away, 1, 1) >= thick / 2 + 0.1) & (thick > 1)] = 2

    return picture(TIMBER[np.nan_to_num(drawing).astype(int)], ~np.isnan(drawing))


def strip():
    light, bark, stone = cut(np.asarray(snapped('field-far')))
    rows = np.arange(HEIGHT)[:, None]
    out = np.zeros((*light.shape, 3))
    # mist lies in the galleries' feet, so their black holes and joints are only a deeper green
    haze = np.clip((rows - 172) / 40, 0, 1) * 0.35
    out[stone] = in_tones(np.clip(stretched(light, 20, 215) * 0.85 + 0.12 + haze, 0, 0.92), DIM_STONE)[stone]
    out[bark] = in_tones(stretched(light, 40, 225), DIM_WOOD)[bark]
    solid = bark | stone

    whole = picture(np.concatenate([out, out[:, :WIDTH - 504]], 1), np.concatenate([solid, solid[:, :WIDTH - 504]], 1))
    # what is left in the air of the painting's own twigs
    whole = without_specks(whole.transpose(Image.Transpose.FLIP_LEFT_RIGHT), 40)

    hedge = bank(WIDTH, HEIGHT, [(0, 150), (90, 158), (196, 150), (215, 146), (236, 156), (300, 150), (345, 142),
                                 (384, 150), (470, 146), (488, 152), (604, 150)], 11, radius=(4, 9), light=(0.42, 0.8))
    under = picture(in_tones(np.nan_to_num(hedge), DIM_LEAF), ~np.isnan(hedge))
    under.alpha_composite(crane_far())

    trunks = stems()
    under.alpha_composite(trunks)
    under.alpha_composite(whole)
    under.alpha_composite(trunks.crop((0, 0, WIDTH, STEM_FROM)))
    under.alpha_composite(shown(leaves((WIDTH, HEIGHT), SHRUBS, [], 41, day=0.46, distant=True), DIM_LEAF))
    under.alpha_composite(crowns())

    return under
