"""The court and the last gate's shoulder from the side: what is left of a floor over a drowned gallery
(bm_scene_sanctuary_crypt.py). Its slabs lie level on great blocks that came down at every angle, with small ones jammed
between them, and the walk under the gate breaks off at three depths over the water. Every stone is set down by hand on
the screen's own columns and rows, the hindmost first."""
from functools import lru_cache

import numpy as np
from PIL import Image

from bm_art import onto, palette_of, without_specks
from bm_inks import STONE
from bm_kit_heap_light import patchy
from bm_kit_matter import paint
from bm_scene_sanctuary_blocks import pile
from bm_scene_sanctuary_crypt import LEFT, SIZE, TOP, crypt, grid
from bm_scene_sanctuary_depth import farther_in, under_floor
from bm_scene_sanctuary_great import great
from bm_scene_sanctuary_hung import hung
from bm_scene_sanctuary_masonry import laid

# what is open under the court and under the gate: (first column, first row, past the last ones)
BAYS = ((120, 190, 262, 213), (284, 164, 384, 213))

# cut stones, as (left, top, right, bottom, how many rows its bed drops). What one walks on: the court's paving, no slab as long
# or as thick as the next
PAVING = [
    (118, 184, 139, 198, 0), (250, 184, 268, 199, 0), (183, 184, 208, 199, 0), (137, 184, 185, 193, 0), (206, 184, 252, 194, 0),
]
STEPS = [(94, 171, 104, 184, 0), (102, 169, 122, 185, 0), (262, 168, 287, 178, 0)]
# the lotus stone the gate stands on, cracked through, and the two behind that which broke off shorter and longer
PLINTH = [(322, 152, 345, 165, 0), (281, 154, 304, 169, 0), (302, 154, 341, 168, 0)]
BEHIND_PLINTH = [(338, 156, 372, 170, 1), (292, 164, 316, 174, 0)]
FARTHEST = [(366, 158, 398, 177, 1), (322, 166, 356, 172, 0)]
# the pier in the middle, and a pillar of the near wall that still stands in the water
MIDDLE_PIER = [(184, 209, 209, 220, 0), (188, 198, 204, 210, 0)]
# its foot is broader than it, and somebody sits on that (bm_scene_sanctuary_frog.py)
PILLAR = [(306, 204, 342, 213, 0), (317, 198, 339, 205, 0), (323, 188, 334, 199, 0), (323, 175, 334, 189, 0), (319, 168, 338, 176, 0)]
END_PIER = [(376, 172, 398, 185, 0)]

# what lies as it fell, as (its middle, its row, wide, tall, angle). The great ones: a slab of the floor with its head still under the
# paving and its foot in the water, one that slid down against it from the gate's side, and the two that hold up the banks
GREAT = [(236, 210, 50, 15, -17), (278, 198, 60, 22, -23), (386, 198, 36, 17, 17)]
# the two at the left are the largest that are seen whole, so each is drawn by itself (bm_scene_sanctuary_great.py)
FLOOR_SLAB, BANK_STONE = (155, 210, 60, 16, 22), (111, 201, 46, 21, -13)
# jammed in between those
WEDGES = [
    (128, 212, 15, 9, 24), (104, 187, 14, 8, 8), (134, 198, 11, 8, -30), (268, 185, 20, 11, -12), (292, 173, 18, 10, -20), (256, 206, 13, 10, 34), (303, 181, 9, 7, 30),
    (372, 187, 11, 9, -20), (253, 197, 9, 7, -14), (212, 209, 11, 8, -17), (173, 208, 11, 8, 22),
]
# their foot, out of the water
FOOT = [
    (98, 217, 18, 10, 6), (140, 219, 20, 9, -8), (178, 218, 15, 10, -14), (214, 219, 17, 9, 8), (250, 218, 18, 10, 6), (270, 219, 20, 10, -7),
    (300, 215, 19, 12, 10), (322, 218, 20, 9, -5), (341, 217, 17, 10, 10), (360, 218, 20, 9, -6), (374, 211, 15, 10, 14), (392, 214, 16, 12, -10), (349, 213, 8, 6, -26),
]


def body():
    """What no stone covers has the dark a joint has, down to where the kit's own stones lie."""
    x, y = grid()
    rough = patchy(SIZE, (9, 5), 3)
    floor = np.select([x < 104, x < 120, x < 264, x < 280], [172, 171, 187, 171], 155)
    here = (y >= floor) & (y < 212 + rough * 4) & (x >= 101 + rough * 2)

    return paint(np.where(here, np.where(rough > 0.25, 1.0, 0.4), np.nan), STONE['heap'])


def tipped(stones, seed, **look):
    """What lies as it fell, each stone at its own angle."""
    return pile(SIZE, [(x - LEFT, y - TOP, wide, tall, angle) for x, y, wide, tall, angle in stones], seed, **look)


@lru_cache
def stones():
    here = SIZE, (LEFT, TOP)
    odd = lambda *places: {place: dict(odd=True) for place in places}
    looks = {0: dict(band=3), 1: dict(corner=('bl', (13, 9)), band=4), 2: dict(split=(4, 3))}
    out = Image.new('RGBA', SIZE)
    for layer in (
        farther_in(laid(*here, FARTHEST, 61, base=2.2, moss=0.1, looks={0: dict(under=4), 1: dict(under=2)}), 2),
        farther_in(laid(*here, BEHIND_PLINTH, 62, base=2.6, moss=0.1, looks={0: dict(under=4), 1: dict(under=3)})),
        under_floor(tipped(FOOT, 49, base=2.0, moss=0.3, odd=(1, 5, 8, 10))),
        under_floor(laid(*here, PILLAR, 51, base=2.6, moss=0.05, looks={4: dict(moulded=True), 1: dict(moulded=True), 0: dict(under=2)})),
        under_floor(laid(*here, MIDDLE_PIER, 43, base=2.4, moss=0.1)),
        under_floor(laid(*here, END_PIER, 45, base=2.3, moss=0.12)),
        under_floor(great(*here, FLOOR_SLAB, 23, chips=((33, 9, 3, False), (12, 12, 3, True)), crack=((41, 0), (39, 5), (42, 10), (40, 16)), wedges=(17, 22, 27), lichen=((49, 9, 3.4), (45, 11, 2)))),
        under_floor(great(*here, BANK_STONE, 31, chips=((0, 11, 5, False), (27, 8, 2.4, False)), crack=((14, 0), (16, 6), (13, 12), (15, 21)), groove=(12, 17, 40), lichen=((31, 8, 3.4), (26, 9.5, 2)))),
        under_floor(tipped(GREAT, 47, looks=looks, base=2.8, moss=0.16)),
        under_floor(tipped(WEDGES, 48, base=2.6, moss=0.1)),
        under_floor(laid(*here, PLINTH, 46, base=2.7, moss=0.08, looks={2: dict(petals=True), 0: dict(under=3), 1: dict(under=2)})),
        under_floor(laid(*here, STEPS, 42, base=3.2, moss=0.12, looks={2: dict(under=3)})),
        under_floor(laid(*here, PAVING, 52, base=2.8, moss=0.08, looks={3: dict(under=3), 4: dict(under=3), **odd(1)})),
    ):
        out.alpha_composite(layer)

    out.alpha_composite(hung(out, (LEFT, TOP)))

    return out


@lru_cache
def openings():
    """Where the gallery is seen, bay by bay, with no stone and nothing that hangs before it."""
    x, y = grid()
    clear = np.asarray(stones())[..., 3] == 0

    return [clear & (x >= left) & (x < right) & (y >= top) & (y < bottom) for left, top, right, bottom in BAYS]


def face():
    pixels = body()
    seen = np.asarray(crypt())
    for opening in openings():
        pixels[opening] = seen[opening]

    out = Image.fromarray(pixels)
    out.alpha_composite(stones())

    out = without_specks(out, 4)

    return onto(out, palette_of([out], 40))


FACE = {'dress/heap-court-face': face}
