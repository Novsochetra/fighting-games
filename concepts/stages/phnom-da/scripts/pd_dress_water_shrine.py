"""The spirit house's eaves and its light. The painting hung it with a garland as bright as a lamp, two knots of it at the
corners over a toothed row, and at the game's size that was a face: its boards are laid again and one even string of
small marigolds sags along them, and a little oil lamp burns low in its doorway."""
import numpy as np
from PIL import Image

from pd_back_water_fields import tones

BOARDS = dict(zip('prqotvu', tones('000000', '120707', '321816', '512418', '75351f', '934e2c', 'c4743e')))
TOP = 20
EAVES = ['......ooqvvvqqvvvp........',
         '.....ppovvvtqqvvvvpp......',
         '.....pvvtvvqoqqvvvttp.....',
         '....pvvttvqqoqqqvvtttp....',
         '..ppvvttvqqrooqqqvttttpp..',
         '..pvvttttttvvvvttttttttp..',
         '..pvuvvuvvvvuvvvvvvuvvvp..',
         '..pvttttotttttottttottvp..',
         '..ptttoqqqoqqqqoqqqqottp..',
         '...ppqrqqrqqqrqqqrqqqpp...',
         '.....poqqqqqqqqqqqqop.....']
PETALS = tones('8a4a1e', 'b8702a', 'd09a4c')
# the string's two ends and its lowest, and the doorway's sill
STRING, SAG, SILL = ((4, 27), (21, 27)), 3, (12, 37)
FLAMES = [['.a.', '.b.', '.b.'], ['...', '.b.', '.b.'], ['..a', '.b.', '.b.'], ['...', '.a.', '.b.']]
FIRE = {'a': (196, 104, 40), 'b': (238, 178, 92)}
DISH, GLOW = tones('4a2618', '8a4c30'), (58, 30, 18)


def garlanded(pixels):
    (left, row), (right, _) = STRING
    for x in range(left, right + 1):
        share = (x - left) / (right - left)
        y = row + round(SAG * (1 - (2 * share - 1) ** 2))
        pixels[y, x] = (*PETALS[(1, 2, 1, 0)[x % 4]], 255)
        if pixels[y + 1, x, 3] == 255:
            pixels[y + 1, x, :3] = pixels[y + 1, x, :3] // 2


def lamp_lit(pixels, beat):
    x, y = SILL
    room = pixels[y - 6:y, x - 1:x + 3, :3]
    room[room.sum(-1) < 90] = GLOW
    pixels[y, x - 1:x + 2] = (*DISH[1], 255)
    pixels[y, x + 1] = (*DISH[0], 255)
    for row, line in enumerate(FLAMES[beat % len(FLAMES)], y - 3):
        for column, mark in enumerate(line, x - 1):
            if mark in FIRE:
                pixels[row, column] = (*FIRE[mark], 255)


def kept_plain(frame, beat):
    pixels = np.array(frame)
    for row, line in enumerate(EAVES, TOP):
        for column, mark in enumerate(line):
            pixels[row, column] = (*BOARDS[mark], 255) if mark in BOARDS else 0
    garlanded(pixels)
    lamp_lit(pixels, beat)

    return Image.fromarray(pixels)
