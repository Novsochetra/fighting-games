"""The Fig Ruin's scenery: a wood lit green-gold from the upper left, brick towers bound by trees at
three depths, the great fig tower of the second screen, and the roots and leaves that hang in front.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_layers_east_fig.py [name ...]
"""
import sys

import numpy as np
from PIL import Image

import sp_art as art
from sp_layers_east import OUT, Strip, cut, glowing, hazed, numbers, picture, scene, store, sunlit, toned, unpurpled
from sp_layers_east_fig_front import FRONTS, GOLD, SHADE
from sp_layers_east_plants import leafy_ends, leaves_only, recoloured
from sp_zone_fig_corners import corners
from sp_zone_fig_doors import breached, plain_frame
from sp_zone_fig_gold import low_gold
from sp_zone_fig_soft import dedithered
from sp_zone_fig_trunks import barked

GLOW = (236, 234, 164)
MIST = (190, 206, 142)
WOOD = (122, 142, 96)
# somebody's candle inside a doorway, so no opening is a flat dark hole
CANDLE = (255, 180, 90)

TREE = ('fig-mid-r2b', (527, 0, 1290, 672))
OLD_TREE = ('fig-mid-r2', (440, 0, 1290, 672))
WALL = ('fig-mid-r2b', (1088, 175, 1567, 672))
KAPOKS = ('forest-mid', (0, 0, 371, 672))
BOUND = ('moat-mid', (1218, 114, 1568, 672))
TWINS = ('moat-mid', (0, 228, 350, 672))
CROWNED = ('moat-mid', (340, 228, 535, 672))
SAPLING = ('forest-mid', (976, 278, 1185, 672))
RUIN = ('fig-mid-r2', (0, 60, 420, 672))
FRAME = ('fig-mid-r2b', (404, 318, 688, 672))
TRIPOD = ('fig-near', (1076, 69, 1327, 592))
FIG_TOWER = ('tower-fig', (150, 38, 869, 985))


def stored_again(image, name):
    # touched up in one place, a layer keeps the colours it has: found anew, they would shift in every leaf
    has = np.asarray(Image.open(art.GAME / f'{OUT}/{name}.png').convert('RGBA'))
    colours = np.unique(has[has[..., 3] > 0][:, :3], axis=0).astype(float)
    art.save(art.onto(picture(unpurpled(numbers(image))), colours), f'{OUT}/{name}.png')


def shrub(which, light, sat, haze, share, seed=0):
    return hazed(toned(leafy_ends(leaves_only(which), 7 * seed + which), light, sat), haze, share)


def thicket(strip, foot, look, step=118):
    # bushes shoulder to shoulder along the whole strip, so no foot of a tower or tree is ever seen, and a
    # darker row behind them in the gaps
    light, *rest = look
    for at, x in enumerate(range(-60 - step // 2, strip.image.width, step)):
        strip.lay(shrub((at + 1) % 3, light * 0.8, *rest, seed=at + 20), x, foot + 4 + (at * 5) % 7, flip=at % 2 == 0)

    for at, x in enumerate(range(-60, strip.image.width, step)):
        strip.lay(shrub(at % 3, *look, seed=at), x, foot + (at * 7) % 9, flip=at % 2 == 1)

    return strip


def back():
    strip = Strip(504, fill=GLOW)
    for row, colour in ((96, (226, 230, 160)), (128, (212, 222, 152)), (158, MIST)):
        strip.image.paste((*colour, 255), (0, row, 504, 216))

    pale = [(200, 214, 146), (210, 222, 150)]
    paler = [(218, 226, 154), (226, 231, 158)]
    for x, piece in ((-40, OLD_TREE), (120, TREE), (270, KAPOKS), (330, OLD_TREE)):
        strip.lay(recoloured(cut(*piece), paler), x, 168)

    for x, piece in ((30, KAPOKS), (190, OLD_TREE), (400, KAPOKS), (-150, TREE)):
        strip.lay(recoloured(cut(*piece), pale), x, 182)

    return store(strip.image, 'back-fig', 12)


def aged(piece):
    # the far wood's towers are painted rose: old brick under leaves is brown
    values = numbers(piece)
    rose = values[..., 0] > values[..., 1] + 18
    values[rose, 1] = values[rose, 0] * 0.8
    values[rose, 2] = values[rose, 0] * 0.6

    return picture(values)


def far():
    wood = aged(scene('fig-far', (24, 60, 1356, 620), 400))
    strip = Strip(561)
    for x in (0, 400):
        strip.hang(wood, x, -16)

    thicket(strip, 214, (0.85, 0.7, MIST, 0.45), 96)

    return store(low_gold(hazed(strip.image, GLOW, 0.3, 0.9), 300, 200, (66, 140)), 'fig-far', 48)


def mid():
    strip = Strip(750)
    for x, piece, flip in (
        (-30, KAPOKS, False), (52, BOUND, False), (178, TWINS, False), (262, KAPOKS, True),
        (372, CROWNED, False), (440, KAPOKS, False), (520, BOUND, True), (620, SAPLING, False), (672, KAPOKS, True),
    ):
        painted = barked(cut(*piece)) if piece is KAPOKS else cut(*piece)
        strip.lay(sunlit(toned(painted, 0.95, 0.9), GOLD, 0.35), x, 168, flip)

    thicket(strip, 222, (0.75, 0.75, MIST, 0.2))

    return stored_again(low_gold(dedithered(hazed(strip.image, MIST, 0.36)), 410, 200, (74, 146)), 'fig-mid')


def near():
    strip = Strip(1038)
    ruin = toned(breached(corners(cut(*RUIN))), 0.74, 0.6)
    wall, frame = toned(cut(*WALL), 0.74, 0.6), toned(plain_frame(cut(*FRAME)), 0.74, 0.6)
    for x, piece, flip in ((262, ruin, False), (118, wall, False), (790, frame, False), (980, ruin, True)):
        strip.lay(piece, x, 176, flip)

    for x, piece, flip in ((-70, TREE, True), (30, TREE, False), (540, OLD_TREE, False), (800, TREE, True)):
        strip.lay(sunlit(toned(cut(*piece), 0.9, 0.95), GOLD, 0.45), x, 176, flip)

    # the diggers' hoisting frame, back among the trunks behind their camp
    strip.lay(toned(cut(*TRIPOD), 0.8, 0.7), 736, 180)
    thicket(strip, 226, (0.6, 0.7, SHADE, 0.2))

    return stored_again(dedithered(hazed(strip.image, WOOD, 0.14)), 'fig-near')


def tower():
    strip = Strip(400)
    great = sunlit(toned(cut(*FIG_TOWER, loose=True), 0.95, 0.7), GOLD, 0.24, 130)
    strip.lay(glowing(great, [(73, 166, 24, 44)], CANDLE, 0.4, 0.5), 88, 156)
    for which, light, x, foot in ((2, 0.46, 84, 229), (0, 0.6, -10, 212), (1, 0.6, 180, 214)):
        strip.lay(shrub(which, light, 0.75, SHADE, 0.1), x, foot)

    return store(hazed(strip.image, WOOD, 0.13), 'fig-tower', 32)


LAYERS = {'back': back, 'far': far, 'mid': mid, 'near': near, 'tower': tower, **FRONTS}


if __name__ == '__main__':
    for name in sys.argv[1:] or LAYERS:
        LAYERS[name]()
