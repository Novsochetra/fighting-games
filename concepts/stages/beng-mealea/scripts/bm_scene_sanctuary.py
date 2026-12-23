"""The planes behind and before the Fallen Sanctuary, the court of the Ap: one screen, seen for a minute
and a half, so all of them are set to the pixel for the camera that holds still over it.

    python bm_scene_sanctuary.py            # all of them
    python bm_scene_sanctuary.py heap-near  # some
    python bm_scene_sanctuary.py lights     # all light in it, once the rest of it stands (bm_scene_sanctuary_relit.py)

Every strip but the sky's is the screen and 16 pixels more on either side, for the shakes.
"""
import sys

import numpy as np
from PIL import Image, ImageOps

from bm_art import onto, palette_of, save
from bm_scene_sanctuary_air import AIR, FX
from bm_scene_sanctuary_bays import ON_WATER
from bm_scene_sanctuary_boulder import boulder, tilted
from bm_scene_sanctuary_candles import CANDLES
from bm_scene_sanctuary_face import FACE
from bm_scene_sanctuary_fig import fig, over_bank
from bm_scene_sanctuary_frog import FROG
from bm_scene_sanctuary_gaps import closed_up
from bm_scene_sanctuary_front import front
from bm_scene_sanctuary_glows import GLOWS
from bm_scene_sanctuary_growth import GROWTH, fern
from bm_scene_sanctuary_heaps import LOW, MID, NEAR, TALL, heap, misted
from bm_scene_sanctuary_evening import EVENING
from bm_scene_sanctuary_hoist import HOIST
from bm_scene_sanctuary_leaves import LEAVES
from bm_scene_sanctuary_life import LIFE
from bm_scene_sanctuary_offer import OFFERED
from bm_scene_sanctuary_pillars import PILLARS
from bm_scene_sanctuary_relit import lights
from bm_scene_sanctuary_relit_small import small_lights
from bm_scene_sanctuary_ring import rim
from bm_scene_sanctuary_shaft import mouth
from bm_scene_sanctuary_sky import clouds, sky
from bm_scene_sanctuary_trees import giant
from bm_scene_sanctuary_tufts import TUFTS
from bm_scene_sanctuary_walk import WALKS
from bm_scene_sanctuary_water import WATERS

FOLDER = 'backdrops/beng-mealea'
PAD = 16
WIDE = 384 + PAD * 2
# the air before each ring: the farther, the paler
MID_AIR, NEAR_AIR = (92, 158, 154), (56, 122, 130)
# and where the moon comes down through it, over the altar
LIT_AIR = (84, 154, 156)


def strip(*items):
    """(picture, x, top) on the screen's own columns."""
    out = Image.new('RGBA', (WIDE, TALL))
    for picture, x, top in items:
        left = x + PAD
        out.alpha_composite(picture.crop((max(0, -left), max(0, -top), picture.width, picture.height)), (max(0, left), max(0, top)))

    return out


def shifted(points):
    return [(x + PAD, row) for x, row in points]


# left of it a heap has the moon on its right
MOON_OVER = 215


def ring(kinds, seeds, *lines):
    """One heap for every skyline, all on one strip."""
    wide = WIDE + 32
    out = Image.new('RGBA', (wide, TALL))
    for seed, points in zip(seeds, lines):
        if points[0][0] < MOON_OVER:
            turned = [(wide - 1 - x, row) for x, row in reversed(shifted(points))]
            out.alpha_composite(ImageOps.mirror(heap(wide, turned, kinds, seed)))
        else:
            out.alpha_composite(heap(wide, shifted(points), kinds, seed))

    return out.crop((0, 0, WIDE, TALL))


def mid():
    stones = ring(
        MID, (5, 8),
        [(-20, 92), (30, 108), (66, 118), (100, 128), (128, 142), (160, 152), (196, 162), (222, 168)],
        [(204, 170), (232, 164), (252, 158), (276, 148), (300, 134), (330, 118), (360, 104), (404, 90)],
    )

    return misted(stones, MID_AIR, 0.56, (132, 176), 0.26)


def far():
    """Both on one strip: the camera never moves over the court, so nothing slides between them."""
    return closed_up(Image.alpha_composite(rim(WIDE, PAD), mid()), ('heap-near', 'heap-crown-left', 'heap-fig'))


# its trunk stands behind the hoist, whose rope hangs from one of its boughs
GIANT_AT = (-12, 26)


def aired(stones):
    return misted(stones, NEAR_AIR, 0.44, (140, 184), 0.2, 18)


def feet():
    """What rolled down before the great tree's roots."""
    return aired(ring(
        LOW, (13, 16),
        [(-20, 150), (40, 146), (66, 142), (92, 145), (118, 141), (140, 147), (158, 152), (176, 163), (194, 172), (214, 178)],
        [(206, 182), (224, 175), (240, 170), (258, 160), (284, 152), (404, 146)],
    ))


def near():
    behind = ring(NEAR, (3, 6), [(-20, 82), (6, 90), (30, 106), (58, 120), (88, 132), (120, 141), (150, 148), (164, 158)], [(250, 162), (268, 148), (290, 130), (318, 112), (350, 98), (404, 84)])

    behind.alpha_composite(boulder(behind.size, PAD))
    out = aired(behind)
    out.alpha_composite(misted(tilted(behind.size, PAD), LIT_AIR, 0.42, (140, 184), 0.2, 8))
    out.alpha_composite(feet())
    # what grows on their backs keeps a block from being one bare box under the mist
    for which, x, foot in BUSHES:
        bush = aired(fern(which))
        out.alpha_composite(bush, (x + PAD, foot - bush.height))

    return onto(out, palette_of([out], 40))


# (which fern, its column, the row under its foot) on the near heaps
BUSHES = (('c', 156, 167), ('a', 176, 178), ('b', 148, 154), ('c', 226, 176), ('b', 280, 158), ('a', 243, 166), ('a', 17, 113))


def left_giant():
    """On a strip of its own, as it leans with the air, and clear where stones lie before its roots."""
    pixels = np.asarray(strip((giant(), *GIANT_AT))).copy()
    pixels[np.asarray(feet())[..., 3] > 0] = 0

    return Image.fromarray(pixels)


PLANES = {
    'heap-sky': sky,
    'heap-clouds': clouds,
    'heap-far': far,
    'heap-near': near,
    'heap-crown-left': left_giant,
    'heap-fig': fig,
    'heap-front': front,
}


# what stands in the court itself
STANDING = {
    **PILLARS,
    **WALKS,
    **FACE,
    **WATERS,
    **ON_WATER,
    **OFFERED,
    **CANDLES,
    'dress/heap-fig-root': over_bank,
    'dress/heap-hoist-mouth': mouth,
}

if __name__ == '__main__':
    everything = {**PLANES, **AIR, **STANDING, **GROWTH, **HOIST, **EVENING, **LEAVES, **LIFE, **FROG, **TUFTS, **FX, **GLOWS, **lights(), **small_lights()}
    asked = [*lights(), *small_lights()] if sys.argv[1:] == ['lights'] else sys.argv[1:]
    for name in asked or everything:
        picture = everything[name]()
        thin = name.startswith(('heap-mist', 'fx/'))
        print(save(picture, f'{FOLDER}/{name}.png', 40, soft=thin).name, picture.size)
