"""The three reeds a Reed Diver may breathe through, so no two that show at once are the same mark: a tall
one with a blade left on it, one that leans with its tip snapped over, and a short stub with a leaf let
down on the water. Olive straw, with a pewter ring where each comes out of the flood."""
import numpy as np
from PIL import Image

from pd_art import home

STRAW = {'d': (58, 54, 34), 'k': (78, 72, 44), 'm': (124, 116, 70), 'l': (168, 158, 104), 'h': (194, 186, 136), 'g': (92, 104, 58), 'e': (62, 74, 44)}
RING = [(150, 162, 164), (196, 206, 206)]
# from the tip down to the water; the last row stands on its line, the stalk's middle in column 5
REEDS = [
    ['....h......', '....lk.....', '....lmk....', '....lmk....', '....ddd..g.', '....lmk.ge.', '....lmkge..', '....lmge...', '....lmk....', '....ddd....',
     '....hmk....', '....lmk....', '....lmk....', '....lmk....'],
    ['......lmm..', '......lkmk.', '.....lmk.m.', '.....lmk.k.', '.....ddd...', '....hmk....', '....lmk....', '....lmk....', '....lmk....', '...ddd.....', '...lmk.....'],
    ['.....h.....', '.....lm....', '.g...lmk...', 'g.gg.ddd...', 'e...elmk...', '.....lmk...', '.....lmk...', '.....lmk...'],
]
# how high the swell lifts it, a beat at a time
SWELL = (0, 1, -1, 0)
# the reed's column and the water's row in the flood's own small pictures of it
STALK, LINE = 7, 17


def ring(beat):
    """The flood's ring round a reed, without the reed, its straw white gone to pewter."""
    pixels = np.asarray(Image.open(home(f'fx/reed-{beat}.png')).convert('RGBA')).copy()
    pixels[: LINE - 1] = 0
    straw = (pixels[..., 0].astype(int) - pixels[..., 2] > 30) & (pixels[..., 3] > 0)
    pixels[straw] = 0
    seen = pixels[..., 3] > 0
    pixels[seen, :3] = np.array(RING)[(pixels[seen, 0] > 210).astype(int)]

    return pixels


def reed(kind, beat):
    """On the canvas of the flood's own reed, its foot in the water."""
    pixels = ring(beat)
    rows = REEDS[kind]
    top = LINE - len(rows) + 1 - SWELL[beat]
    for row, line in enumerate(rows):
        for column, mark in enumerate(line):
            if mark != '.' and top + row <= LINE:
                pixels[top + row, STALK - 5 + column] = (*STRAW[mark], 255)
    if SWELL[beat] > 0:
        pixels[LINE] = np.where(pixels[LINE - 1, :, 3:] > 0, pixels[LINE - 1], pixels[LINE])

    return Image.fromarray(pixels)
