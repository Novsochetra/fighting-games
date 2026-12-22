"""The lotus before the eye on the old canal, drawn on the game's own pixels: round pads lying on the
water one over another, a leaf cupped up on its stalk, an open flower, a bud and a seed head; a frog
on one of them. Light from the left, dark as front pieces are."""
from PIL import Image

from pd_art import BACKDROPS
from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_zone_canal_shade import shaded
from pd_zone_canal_things import cane, drawn

# outline, underside, body, lit body, rim, the rim where the light falls on it
LEAF = tones('14211d', '20362a', '2c4a35', '3d6242', '5b8052', '8ba56c')
PETAL = tones('4e2c3c', '7d465c', 'a96a80', 'cf97a2', 'e6c6bf')
POD = tones('3a3524', '6a6038', '96894f')
HEART = (201, 160, 78)
SHADOW = (58, 44, 28)
RING = (190, 186, 164)
FRONT = 0.84
STALK = [LEAF[0], LEAF[1], LEAF[2], LEAF[4]]


def pad(pixels, middle, across, tall=5, slit=0.3):
    """A round pad lying on the water at (column, row) `middle`: its near edge turned down and dark,
    its far rim caught by the light, veins running out from the stalk and a slit to the middle."""
    x0, y0 = middle
    half, deep = across / 2, tall / 2 + 0.4
    shade_on_water(pixels, middle, half, deep)
    for dy in range(-tall, tall + 1):
        for dx in range(-int(half), int(half) + 1):
            if (dx / half) ** 2 + ((dy - 1) / deep) ** 2 <= 1:
                pixels[y0 + dy, x0 + dx] = (*LEAF[0], 255)

    for dy in range(-tall, tall + 1):
        for dx in range(-int(half), int(half) + 1):
            reach = (dx / half) ** 2 + (dy / deep) ** 2
            if reach <= 1:
                tone = LEAF[1] if in_slit(dx, dy, half * slit) else pad_tone(dx, dy, reach)
                pixels[y0 + dy, x0 + dx] = (*tone, 255)


def in_slit(dx, dy, start):
    return dx > start and dy < 0 and abs(dy + (dx - start) * 0.34) < 0.6


def pad_tone(dx, dy, reach):
    if reach > 0.68:
        return LEAF[(5 if dx < 2 else 4) if dy < 0 else 4 if dx < 0 and dy == 0 else 1]

    vein = dy == 0 or abs(abs(dx) - abs(dy) * 4) < 1

    return LEAF[4 if vein and dx < 2 else 3 if dx < 3 or dy < 0 else 2]


def shade_on_water(pixels, middle, half, deep):
    """The pad's shade on the silt under its near side, and a pale line of water off both its ends."""
    x0, y0 = middle
    foot = y0 + int(deep) + 2
    for dx in range(-int(half * 0.6), int(half * 0.75)):
        if foot < pixels.shape[0] and pixels[foot, x0 + dx, 3] == 0:
            pixels[foot, x0 + dx] = (*SHADOW, 150)

    for dx in (*range(-int(half) - 4, -int(half)), *range(int(half) + 1, int(half) + 6)):
        if 0 <= x0 + dx < pixels.shape[1] and pixels[y0 + 1, x0 + dx, 3] == 0:
            pixels[y0 + 1, x0 + dx] = (*RING, 170)


# a leaf cupped upward on its stalk, seen from the side: its near lip hangs, its hollow is dark
CUP = ['....5554.......44.....',
       '..5544445555554443....',
       '.5443322223344444333..',
       '54432111111122333332..',
       '443332211112233333321.',
       '.33333322223333333211.',
       '..2333333333333322110.',
       '...22333343333222110..',
       '.....1223332222110....',
       '.......01122110.......']
# an open flower: petals out to both sides, the light on the left ones, its heart gold
FLOWER = ['........4.........',
          '.......343........',
          '...4...343...3....',
          '...43.23332.33....',
          '...3432333233 2...',
          '.4.2343232332 2.3.',
          '.344.33yyy33.332..',
          '..33433yyy323332..',
          '...233432234 32...',
          '....1223332211....',
          '......11211.......']
BUD = ['..4..',
       '.343.',
       '.3432',
       '43322',
       '33322',
       '33221',
       '.2211',
       '..1..']
SEEDS = ['.222222.',
         '21o1o112',
         '.111111.',
         '..0110..',
         '...00...']


def stamped(pixels, picture, corner, ramp):
    x0, y0 = corner
    for row, line in enumerate(picture):
        for column, mark in enumerate(line):
            if mark in '. ':
                continue

            tone = HEART if mark == 'y' else ramp[0] if mark == 'o' else ramp[int(mark)]
            pixels[y0 + row, x0 + column] = (*tone, 255)


def stalk(pixels, foot, head):
    cane(pixels, [foot, ((foot[0] + head[0]) // 2 + 1, (foot[1] + head[1]) // 2), head], STALK, 2, 99)


def flowering():
    """The clump of the first screen: three pads, the cupped leaf over them, a flower and a bud."""
    pixels = drawn(66, 32)
    stalk(pixels, (20, 27), (17, 10))
    stalk(pixels, (44, 27), (46, 12))
    stalk(pixels, (33, 27), (32, 13))
    pad(pixels, (50, 26), 25)
    pad(pixels, (14, 25), 23, slit=0.1)
    pad(pixels, (32, 28), 27)
    stamped(pixels, CUP, (6, 3), LEAF)
    stamped(pixels, BUD, (30, 7), PETAL)
    stamped(pixels, FLOWER, (38, 3), PETAL)

    return shaded(picture_of(pixels), FRONT)


def with_frog():
    """The clump before the stakes: a bud and a seed head leaning apart, and a frog on the near pad."""
    pixels = drawn(60, 28)
    stalk(pixels, (12, 24), (9, 9))
    stalk(pixels, (19, 24), (22, 7))
    pad(pixels, (13, 21), 22, slit=0.2)
    pad(pixels, (50, 22), 17, tall=4)
    pad(pixels, (34, 24), 28)
    stamped(pixels, BUD, (7, 2), PETAL)
    stamped(pixels, SEEDS, (18, 2), POD)
    picture = picture_of(pixels)
    picture.alpha_composite(shaded(Image.open(BACKDROPS / 'dress/frog-0.png'), 0.66), (28, 14))

    return shaded(picture, FRONT)
