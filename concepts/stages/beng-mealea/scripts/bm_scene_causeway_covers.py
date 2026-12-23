"""The two covers at the causeway's end: the raiders' bamboo, a red krama over it clear of the pole on its left
(`dress/moat-hide-bamboo`), and a lintel waiting for the raft, a branch of leaves carved
along it (`dress/moat-hide-lintel`)."""
import numpy as np
from PIL import Image

from bm_inks import SHARED, in_light
from bm_props_matter import grounded
from bm_save import BACKDROPS, home_of
from bm_scene_causeway_block import Sheet, lay, outlined, stone
from bm_scene_causeway_green import moss, mossed, tuft

# where the krama hangs on the shared picture, and how far to the left it goes on the shorter one
KRAMA, MOVED = (18, 3, 28, 16), -2
# what of the shared stack is left out: one of its courses, so it lies lower than the fence beside it, and a few
# columns between its two ropes
COURSES, SHORTER = (21, 26), (23, 33)


def bamboo():
    whole = Image.open(home_of(BACKDROPS / 'dress/hide-bamboo.png')).convert('RGBA')
    pixels = np.asarray(whole).copy()
    left, top, right, foot = KRAMA
    patch = pixels[top:foot, left:right].copy()
    red = (patch[..., 0].astype(int) > patch[..., 1].astype(int) + 60) | ((patch[..., :3].astype(int).sum(-1) < 130) & (patch[..., 3] > 0))
    pale = np.zeros(red.shape, bool)
    pale[1:-1, 1:-1] = red[1:-1, :-2] & red[1:-1, 2:]
    cloth = (red | pale) & (patch[..., 3] > 0)

    # the canes go on where it hung, from their own next columns; over them is air
    beside = pixels[top:foot][:, right + 1 + np.arange(right - left) % 6].copy()
    beside[:4] = 0
    pixels[top:foot, left:right][cloth] = beside[cloth]

    low = np.delete(np.delete(pixels, slice(*COURSES), 0), slice(*SHORTER), 1)
    at = left - MOVED
    low[top + 1:foot + 1, at:at + right - left][cloth] = patch[cloth]

    return Image.fromarray(in_shade(low))


def in_shade(pixels):
    """The canes a step or two down their own ramp, as a slab hangs over them; the krama keeps its red."""
    ramp = in_light(SHARED['bamboo'], 'moat')
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    cane = (pixels[..., 3] == 255) & (green >= red - 14) & (green > blue + 40) & (red + green > 200)
    step = np.abs(pixels[..., None, :3].astype(int) - ramp[None, None]).sum(-1).argmin(-1)
    pixels[cane, :3] = ramp[np.clip(step[cane] - 1 - (step[cane] > 4), 1, len(ramp) - 1)]

    return pixels


# one turn of the carved branch: its stem goes up and down, a leaf curls into each bend
SCROLL = (
    '...oOo........',
    '..oOcoo....o..',
    '..Oc.cOo..oOo.',
    '..Oco.oO.oOcOo',
    'o.oOo.oOoOc.cO',
    'Oo.o..oOOc..oO',
    'cOo..oOc.oOooO',
    '.cOooOc..cOOoc',
    '..cooc....cc..',
)
LEVELS = {'O': 6.2, 'o': 4.8, 'c': 1.0, '.': 2.4}


def lintel():
    sheet = Sheet(52, 34, 13)
    # what it lies on: three blocks and the dark between them
    lay(sheet, np.full((7, 44), 0.7), (4, 25), 'stone')
    for left, top, wide, tall, tone, ink in ((2, 24, 14, 10, 3.4, 'stone'), (18, 26, 12, 8, 2.8, 'odd_stone'), (34, 24, 15, 10, 2.9, 'stone')):
        stone(sheet, (left, top, wide, tall), tone, ink, chips=3, alone=True)

    # its two mouldings and the band between them
    stone(sheet, (0, 5, 51, 20), 3.2, chips=1, alone=True)
    for row, tone in ((5, 6.4), (6, 5.2), (7, 4), (8, 1), (20, 5.4), (21, 4), (22, 3), (23, 1.4)):
        lay(sheet, np.full((1, 49), tone), (1, row), 'stone')

    for x in range(1, 50):
        for y, row in enumerate(SCROLL):
            lay(sheet, np.array([[LEVELS[row[(x - 1) % 14]]]]), (x, 10 + y), 'stone')

    lay(sheet, np.full((2, 49), 2.4), (1, 9), 'stone')
    # broken off on the slant at its right end
    for row in range(5, 25):
        sheet.tone[row, 51 - max(0, 5 - (row - 5) // 3):] = np.nan

    mossed(sheet, (0, 4, 22, 24), 0.75)
    moss(sheet, 4, 15, 5, 5)
    # two turns of rope to lift it by
    for left in (13, 38):
        for row in range(4, 25):
            lay(sheet, np.array([[4.4, 2.8, 1] if row % 2 else [3, 4.6, 0.8]]), (left, row), 'rope')

    tuft(sheet, 32, 33, 5, 5, 3)

    return grounded(outlined(sheet.painted()), 'moat')
