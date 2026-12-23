"""What the gate house's painting loses when it is made as small as the game has it: the carving on its pillars
and its frieze, drawn again pixel by pixel."""
import numpy as np
from PIL import Image

from bm_inks import STONE

BODY, CUT, LIT = STONE['moat'][4], STONE['moat'][3], STONE['moat'][5]
DARK = STONE['moat'][2]
# the first column of every pillar's face, and the rows of its carved band
PILLARS, WIDE, BAND = (22, 66, 110, 154), 11, 75
LOTUS = (
    '.....l.....',
    '....loo....',
    '.l..loo..o.',
    '.lo.ooo.oo.',
    '.loo.o.ooo.',
    '..ooo.ooo..',
    '...ooooo...',
)
# a row of leaves for the frieze, and the rows and bays it lies in
LEAVES = ('..a..', '.aba.', 'ab.ba', '.aaa.')
FRIEZE, BAYS = 49, ((36, 64), (80, 108), (124, 152))


def carved(pixels, left, fate):
    """The band's lotus; time has taken the upper half of one, and moss lies over most of another."""
    for down, row in enumerate(LOTUS):
        for across, letter in enumerate(row):
            worn = (fate == 'worn' and down + across * 0.35 < 4.2) or (fate == 'mossy' and across > 2 + down * 0.8)
            tone = {'o': CUT, 'l': LIT, '.': BODY}['.' if worn else letter]
            pixels[BAND + down, left + across, :3] = LIT if across == 0 else tone


def frieze(pixels, left, right):
    for down, row in enumerate(LEAVES):
        for x in range(left, right):
            letter = row[(x - left) % len(row)]
            pixels[FRIEZE + down, x, :3] = {'a': CUT, 'b': BODY, '.': DARK}[letter]


def mended(house):
    pixels = np.asarray(house).copy()
    for left, fate in zip(PILLARS, ('', 'worn', '', 'mossy')):
        carved(pixels, left, fate)

    for left, right in BAYS:
        frieze(pixels, left, right)

    return Image.fromarray(pixels)
