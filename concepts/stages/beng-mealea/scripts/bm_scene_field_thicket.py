"""The thicket behind the fight: a dark bank of leaves and ferns with fallen things of the temple in it,
and near-black giants that frame the zone. Its band behind a fighter's body stays plain."""
import numpy as np
from PIL import Image

from bm_art import pieces, snapped
from bm_scene_field_ferns import fern
from bm_scene_field_giants import planted, tree
from bm_scene_field_grown import grown, moss_side
from bm_scene_field_leaves import bank
from bm_scene_field_ruin import porch
from bm_scene_field_tones import DARK_BARK, THICKET, WOOD_STONE, in_tones, lightness, picture, stretched

WIDTH, HEIGHT = 1296, 216
FOOT = 176

# (which, its middle, the row of its foot, its bark's seed, the side its moss is on, how it grew)
GIANTS = [
    ('broad', 168, 180, 5, 'left', dict(lean=9, bow=-4, narrow=0.84, burls=[(-1, 64, 4)], ways=[[(0.8, -4, 2), (0.3, 50, 2), (0.7, 96, 1.8), (0.2, 140, 1.6), (0.5, 176, 1)]])),
    ('straight', 214, 178, 9, 'right', dict(lean=-9, bow=-5, narrow=0.78, burls=[(1, 88, 3)])),
    ('old', 742, 182, 7, 'left', dict(lean=-12, bow=4, narrow=0.8, burls=[(1, 58, 4.4)], ways=[[(-0.9, -4, 2.2), (-0.4, 44, 2.4), (-0.7, 90, 2), (-0.1, 130, 1.8), (-0.4, 172, 1.2)]])),
    ('old', 1122, 184, 13, 'right', dict(lean=10, bow=3, narrow=0.86, ways=[[(0.4, -4, 2), (0.7, 60, 2.2), (0.1, 112, 2), (0.4, 170, 1.4)]])),
    ('straight', 1186, 180, 4, 'left', dict(lean=-6, bow=6, narrow=0.8, burls=[(1, 96, 3)], ways=[[(-0.6, -4, 2.2), (-0.1, 44, 2.2), (0.5, 84, 2), (0.1, 122, 1.8), (-0.8, 152, 1.6), (-1.7, 178, 1.1)]])),
]
TOPS = [
    (0, 150), (120, 158), (200, 150), (262, 170), (330, 162), (384, 172), (440, 168), (520, 158), (600, 166),
    (690, 156), (760, 168), (830, 160), (905, 176), (985, 178), (1040, 160), (1110, 152), (1180, 164), (1296, 150),
]
FERNS = [(236, 172, 22), (352, 170, 26), (418, 176, 18), (512, 166, 24), (668, 164, 22), (806, 168, 26), (1032, 170, 24), (1146, 160, 28)]
# (which painting, which of its pieces, middle, foot)
FALLEN = [('field-near', 0, 306, 176), ('field-mid', 0, 1066, 178)]
# the porch (bm_scene_field_ruin.py): its middle, its foot
PORCH = (454, 180)


def fallen(sheet, number):
    """A stone thing of the paintings in the thicket's own shade, its light turned to the left."""
    piece = pieces(snapped(sheet))[number][1].transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    pixels = np.asarray(piece)
    leaf = (pixels[..., 1].astype(int) > pixels[..., 2].astype(int) + 34)
    light = stretched(lightness(pixels), 18, 205) * 0.86 + 0.06
    toned = np.where(leaf[..., None], in_tones(light, THICKET), in_tones(light, WOOD_STONE))

    return picture(toned, pixels[..., 3] > 0)


def standing(out, piece, middle, foot):
    out.alpha_composite(piece, (max(0, middle - piece.width // 2), max(0, foot - piece.height)))


def shown(light, tones):
    return picture(in_tones(np.nan_to_num(light), tones), ~np.isnan(light))


def thicket():
    out = Image.new('RGBA', (WIDTH, HEIGHT))
    for name, middle, foot, seed, side, grew in GIANTS:
        light = grown(tree(name, foot, seed), seed, **grew)
        stem = shown(light * 0.78, DARK_BARK)
        stem.alpha_composite(shown(moss_side(light, seed, side), THICKET))
        planted(out, stem, middle)

    for sheet, number, middle, foot in FALLEN:
        standing(out, fallen(sheet, number), middle, foot)

    standing(out, porch(), *PORCH)
    leaves = np.full((HEIGHT, WIDTH), np.nan)
    for i, (x, foot, size) in enumerate(FERNS):
        fern(leaves, x, foot + 4, size, 60 + i, 0.72)

    out.alpha_composite(shown(leaves, THICKET))
    out.alpha_composite(shown(bank(WIDTH, HEIGHT, [(x, row + 6) for x, row in TOPS], 41, radius=(4, 9), light=(0.16, 0.72)), THICKET))

    return out
