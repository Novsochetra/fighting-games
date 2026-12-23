"""The two ledges of the court one jumps onto, and nothing alike in them: at the left the end of the long
carved lintel, high on a block and on a pillar's drums; at the right a slab as it came from the quarry, low and
thick, split along its wedge marks, on a stump and a tipped block. Roots hang under the first."""
import numpy as np
from PIL import Image, ImageOps

from bm_art import outlined
from bm_inks import OUTLINE
from bm_scene_field_roots import limb
from bm_scene_sanctuary_fig import barked
from bm_scene_sanctuary_masonry import laid
from bm_scene_sanctuary_pillars import farther
from bm_scene_sanctuary_planes import in_shade, moon_edged, turned_away
from bm_scene_sanctuary_stones import mossed, rows, stone

# a ledge's walk line is its second row; what grows on it stands over that
OVER = 12


def stood(size, boxes, seed, looks=None, base=2.3):
    """What holds a ledge up: its stones one on another, each worn its own way (bm_scene_sanctuary_masonry.py)."""
    return laid(size, (0, 0), boxes, seed, base=base, moss=0.08, looks=looks)


def snapped_off(image, seed, deepest):
    """The right end broken away along one long crack, lower the farther out."""
    pixels = np.asarray(image).copy()
    height, width = pixels.shape[:2]
    line = np.linspace(0, deepest, height) + np.random.default_rng(seed).integers(-1, 2, height).cumsum() * 0.5
    for row, by in enumerate(np.maximum(0, line.round().astype(int))):
        pixels[row, width - 1 - by:] = 0

    return Image.fromarray(pixels)


def rooted(size, lines, step=0.5):
    """Thin roots that found their way through a ledge and hang under it."""
    light = np.full((size[1], size[0]), np.nan)
    for i, points in enumerate(lines):
        limb(light, points, 60 + i, 0.56, contrast=0.3, grain=0.06)

    return barked(light, step)


def placed(size, *items):
    out = Image.new('RGBA', size)
    for picture, x, y in items:
        out.alpha_composite(picture, (x, y))

    return out


LEFT, RIGHT = (56, 58), (50, 42)


def turned_about(boxes, width):
    """The same stones seen the other way round, to be drawn with the light on their left and turned back again."""
    return [(width - right, top, width - left, bottom, -lean) for left, top, right, bottom, lean in boxes]


def left_ledge():
    """56 over the court's floor and 40 over the heap's step its outer end stands on. The moon is to the right of it."""
    beam = snapped_off(ImageOps.mirror(turned_away(rows(stone('long'), 0, 22).crop((0, 0, 56, 22)), 0.68, 1)), 4, 7)
    # whoever comes down the step stands before this one, so it is calm and paler than the rest
    foot = stood(LEFT, turned_about([(1, 32, 19, 42, 0), (3, 21, 21, 33, 0)], LEFT[0]), 12, base=3)
    drums = [(33, 54, 54, 58, 0), (35, 46, 53, 55, 0), (36, 38, 52, 47, 0), (35, 30, 53, 39, 0), (34, 21, 53, 31, 0)]
    post = stood(LEFT, turned_about(drums, LEFT[0]), 15, {0: dict(moulded=True), 2: dict(odd=True)})
    under = farther(ImageOps.mirror(placed(LEFT, (in_shade(foot, 0, 1), 0, 0), (in_shade(post, 0, 3), 0, 0))))
    stones = placed(LEFT, (under, 0, 0), (mossed(beam, 4, 0.2), 0, 0))
    roots = rooted(LEFT, [
        [(24, 18, 1.8), (26, 26, 1.5), (24, 33, 1.2), (26, 41, 0.8)], [(50, 16, 1.6), (54, 21, 1.3), (55, 28, 1.1), (53, 35, 0.8)],
    ], 1.2)

    return moon_edged(placed(LEFT, (roots, 0, 0), (outlined(stones, OUTLINE['heap']), 0, 0)), 0.55, 0)


def right_ledge():
    """40 over the floor, two tones paler than the stones it lies on."""
    slab = laid(RIGHT, (0, 0), [(1, 0, 49, 14, 0)], 27, base=3.3, moss=0.1, looks={0: dict(under=2)})
    drums = [(4, 38, 24, 42, 0), (6, 30, 22, 39, 0), (5, 21, 21, 31, 0), (6, 12, 23, 22, 0)]
    post = stood(RIGHT, drums, 18, {0: dict(moulded=True), 2: dict(odd=True)})
    feet = stood(RIGHT, [(28, 33, 48, 42, 0), (32, 22, 46, 34, 1), (29, 12, 47, 23, 0)], 21, {1: dict(odd=True)})

    under = farther(placed(RIGHT, (in_shade(post, 0, 3), 0, 0), (in_shade(feet, 0, 3), 0, 0)))

    return outlined(placed(RIGHT, (under, 0, 0), (slab, 0, 0)), OUTLINE['heap'])
