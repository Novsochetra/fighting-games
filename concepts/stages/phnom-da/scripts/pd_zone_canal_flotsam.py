"""A mat of water hyacinth in flower that the flood has left between the ferry's lane and the eye: it rides a row
lower on every other beat, a broken ring about it. Flat from the side, light from the left; its water is on row
LINE."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_zone_canal_things import drawn
from pd_zone_canal_wet import SILT, broken

LEAF = tones('1a2d25', '29452f', '3f6239', '5d8445', '86a858')
LILAC = tones('5d5484', '8f83b8', 'c3b6dc', 'efe4f2')
MUD = np.array((116, 104, 72))
# the row of the water in the picture, and the rows it has under it
LINE, UNDER = 24, 6

# a leaf of the hyacinth on its swollen stalk, and its flower: the digit is the tone
PAD = ['.344..',
       '34443.',
       '234321',
       '.2221.',
       '..11..']
SPIKE = ['.3.',
         '232',
         '321',
         '231',
         '121']


def set_down(pixels, lines, corner, ramp):
    x, y = corner
    for row, line in enumerate(lines):
        for column, mark in enumerate(line):
            if mark != '.' and 0 <= y + row < LINE and 0 <= x + column < pixels.shape[1]:
                pixels[y + row, x + column] = (*ramp[int(mark)], 255)


def mat():
    """Leaves crowded together, higher toward the lee side where the wind has heaped them, three spikes over them."""
    chance = np.random.default_rng(8)
    pixels = drawn(62, LINE + UNDER)
    for x in range(3, 59):
        end = min(x - 2, 59 - x)
        pixels[LINE - min(1 + end, 6 + (x > 24) * 2 + x % 3 // 2):LINE, x] = (*LEAF[0], 255)
    for layer in (0, 1, 2):
        for x in range(3 + layer * 2, 52, 6):
            heap = 2 + 6 * np.sin(np.pi * min(1, (x + 6) / 78)) ** 1.6
            low = LINE - 5 - round(heap * (2 - layer) / 2) + int(chance.integers(-1, 2))
            ramp = LEAF if layer == 0 and x % 4 else [LEAF[0], *LEAF[:4]]
            if chance.random() < 0.8:
                set_down(pixels, PAD, (x + int(chance.integers(-1, 2)), low), ramp)
    for x, high in ((17, 13), (34, 17), (42, 13)):
        for row in range(LINE - high + 5, LINE - 7):
            pixels[row, x + 1] = (*LEAF[2], 255)
        set_down(pixels, SPIKE, (x, LINE - high), LILAC)

    return pixels


THINGS = {'mat': mat}


def afloat(which, frame):
    pixels = THINGS[which]()
    dip = frame % 2
    if dip:
        pixels[1:LINE] = pixels[:LINE - 1].copy()
        pixels[0] = 0
    pixels[LINE:] = 0
    foot = np.flatnonzero(pixels[LINE - 1, :, 3])
    pixels[LINE - 1, foot, :3] = pixels[LINE - 1, foot, :3] * 0.5
    dry = pixels[:LINE].copy()
    reach = (1, 3, 4, 2)[frame]
    for x in range(max(0, foot[0] - reach), min(pixels.shape[1], foot[-1] + reach + 1)):
        if broken(x + frame * 2, 14):
            pixels[LINE, x] = (*SILT[3], 230)
        for down in range(1, UNDER):
            source = dry[LINE - 1 - down * 2, x]
            if source[3] and (broken(x + down * 9 + frame, 51 + down) or down % 3 == 1):
                pixels[LINE + down, x] = (*(source[:3] * 0.56 + MUD * 0.44).astype(int), 200 - down * 22)

    return picture_of(pixels)
