"""The niche of the last camp, that somebody still brings flowers to, out of the second paintings: a plain wall of
the gallery's stones behind a stone lotus, two candles and a string of marigolds.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_niche.py
"""
import numpy as np
from PIL import Image
from scipy.ndimage import label

from bm_art import save
from bm_inks import CLAY, LOTUS, MARIGOLD
from bm_kit_pass_inks import DAMP, SLATE
from bm_scene_pass_garland import garland
from bm_scene_pass_parts import spread, stones_of
from bm_scene_pass_sets import FOLDER, STONE, kept, piece
from bm_scene_pass_stone import painted

OFFERED = np.vstack([MARIGOLD, LOTUS[2:], CLAY[1:5]])
# where the painting's own string of flowers hangs, how much of it is the lintel, and the petals on its sill
STRUNG, LINTEL = np.s_[21:58, 22:76], 19
PETALS = ((30, 90, 3), (33, 91, 2), (41, 91, 4), (56, 91, 3), (60, 90, 2), (69, 91, 4), (72, 91, 3))


def niche():
    """The niche drawn in by a third, a plain wall of the gallery's own stones behind what is offered: its light
    is laid on by the zone (bm_scene_pass_shrine.py), as every lamp's is."""
    box, spans = (376, 33, 498, 160), dict(columns=((0, 34), (46, 76), (88, 122)), rows=((0, 52), (68, 127)))
    small = np.asarray(kept(piece(box, STONE, OFFERED), **spans)).copy()
    small[STRUNG] = 0
    # its lintel is shortened at a joint, or a tuft of moss would be cut through
    small[:LINTEL] = np.asarray(kept(piece(box, STONE), columns=((0, 63), (87, 122))))[:LINTEL]

    tall, wide = small.shape[:2]
    pixels = np.asarray(painted(spread(stones_of('pass', base=0.46, bite=0.42), wide, tall, 300, 60))).copy()
    y, x = np.mgrid[0:tall, 0:wide]
    inside = (x > 15) & (x < wide - 16) & (y > 18) & (y < tall - 17)
    pixels[~inside] = 0

    # the painted candles go: their wax was paler than their flames
    small[inside] = 0
    # the shade of its frame on the wall behind, the reveal at its right in the light
    for column, tone in ((16, 0), (17, 1), (18, 2), (wide - 17, 0), (wide - 18, 4), (wide - 19, 3)):
        pixels[19:tall - 17, column, :3] = SLATE[tone]

    for row, tone in ((19, 0), (20, 1), (21, 1), (22, 2)):
        pixels[row, 17:wide - 17, :3] = SLATE[tone]

    out = Image.fromarray(pixels)
    out.alpha_composite(Image.fromarray(small))
    out.alpha_composite(lotus(box), (wide // 2 - LOTUS_WIDE // 2, LOTUS_ON))
    pixels = np.asarray(out).copy()
    for left in (CANDLES[0], CANDLES[1]):
        candle(pixels, left, tall - 18)

    garland(pixels)
    for column, row, tone in PETALS:
        pixels[row, column:column + 2] = (*MARIGOLD[tone], 255)

    return Image.fromarray(pixels)


def lotus(box):
    """The stone lotus whole, out to the tips of its last petals, by itself."""
    whole = np.asarray(piece(box, LOTUS[1:], STONE[:1], DAMP[2:6], calm=False).crop(LOTUS_IN)).copy()
    names, _ = label(whole[..., 3] > 0, np.ones((3, 3)))
    whole[names != np.bincount(names[names > 0]).argmax()] = 0

    return Image.fromarray(whole)


# where the lotus lies in the painting, how wide it is, and the row of the niche its top is on
LOTUS_IN, LOTUS_WIDE, LOTUS_ON = (40, 81, 81, 107), 41, 65
CANDLES = (22, 70)
# wax in the shade of its own flame, only its left edge and its melted rim lit
WAX = ('.kkkkk.', 'khhomdk', 'khoommk', 'khoomdk', 'khomddk', 'khoomdk', 'khomddk', 'khoomdk', 'kcccccdk', '.kkkkkk')
WAXEN = dict(k='#3a2c26', h='#d9ab69', o='#b98a54', m='#9a6f45', d='#765238', c='#8a5a38')


def candle(pixels, left, foot):
    top = foot - len(WAX) + 1
    for row, line in enumerate(WAX):
        for column, letter in enumerate(line):
            if letter in WAXEN:
                code = WAXEN[letter]
                pixels[top + row, left + column] = (*(int(code[i:i + 2], 16) for i in (1, 3, 5)), 255)


if __name__ == '__main__':
    print(save(niche(), f'{FOLDER}/dress/pass-niche.png', most=120))
