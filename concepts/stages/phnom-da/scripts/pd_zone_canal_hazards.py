"""What the flood drives down the old canal into the ferry: a log, a snag with its branches up, a dugout keel
up. Each throws white water off its leading end, the left one, so that it reads as coming on and never as
a raft to stand on. Frames lie side by side as the lake's drift has them; light from the left."""
import numpy as np
from PIL import Image

from pd_art import GAME
from pd_back_water_fields import tones
from pd_zone_canal_gate_growth import creeper
from pd_zone_canal_limbs import limb
from pd_zone_canal_things import drawn
from pd_zone_canal_trunk import OVER, trunk
from pd_zone_canal_wet import SILT, broken

FRAME = (80, 36)
LINE = 29
HULL = tones('1f1a18', '37291f', '573f2c', '7a5a3c', 'a17c54', 'c6a274')
FOAM = [(158, 147, 120), (208, 203, 180), (240, 238, 224)]
# the wave before it, from its crest at the left: # white, + foam, o silt lifted
BOW = ['....##......',
       '..##++#.....',
       '.#+++oo+#...',
       '#+++oooo++#.',
       '++ooo+oooo++',
       '.++++..+++..']


# a trunk torn out with its roots: how thick it is from them to where it broke, and what is taken of the painting
LOG, FELLED = [(0, 17), (0.14, 14.5), (0.55, 13), (1, 11.5)], (300, 1176)
LOG_TOP = 17
ROOTS = [(((17, 21), (11, 15), (13, 6)), (6, 1.4)), (((16, 23), (8, 21), (5, 14)), (5, 1.2)), (((16, 26), (10, 27), (7, 30)), (5, 3)),
         (((19, 18), (18, 12), (22, 9)), (3, 1))]


def log(pixels):
    for points, ends in ROOTS[:3]:
        limb(pixels, points, ends, 61)
    wood = trunk(64, LOG, FELLED)[:FRAME[1] - LOG_TOP + OVER]
    part = pixels[LOG_TOP - OVER:, 15:15 + wood.shape[1]]
    solid = wood[..., 3] > 0
    part[solid] = wood[solid]
    for points, ends in ROOTS[3:]:
        limb(pixels, points, ends, 61)


def snag(pixels):
    limb(pixels, [(10, 25), (36, 23), (70, 27)], (8, 5), 71)
    for points, ends in ((((26, 22), (33, 12), (31, 4)), (4, 1.4)), (((32, 13), (40, 8), (42, 3)), (2, 1)),
                         (((46, 22), (54, 15), (64, 13)), (3.4, 1.2)), (((55, 15), (57, 8)), (2, 1)),
                         (((14, 22), (11, 15)), (3, 1.6))):
        limb(pixels, points, ends, 72)
    creeper(pixels, 36, 11, 9, np.random.default_rng(4))


def capsized(pixels):
    """Keel up: a long low back, a seam along it, a sprung strake, the water already over both its ends."""
    for x in range(8, 74):
        share = (x - 8) / 65
        top = round(LINE - 2 - 11 * np.sin(np.pi * min(1, share * 1.08 + 0.02)) ** 0.62)
        for row in range(top, LINE):
            down = row - top
            tone = 5 if down == 0 else 4 if down == 1 else 3 - down // 4
            tone -= down in (4, 8) and (x + down) % 19 > 1
            tone -= x > 52
            pixels[row, x] = (*HULL[int(np.clip(tone, 0, 5))], 255)
        if top <= LINE - 12:
            pixels[top - 1, x] = (*HULL[3 if x % 13 else 1], 255)
    for step in range(9):
        pixels[LINE - 6 - step // 3, 60 + step] = (*HULL[4], 255)


def in_the_flood(pixels, seed):
    """Wet along the water, cut there, white before it and broken foam trailing off behind."""
    solid = pixels[..., 3] > 0
    pixels[LINE - 2:LINE, :, :3] = pixels[LINE - 2:LINE, :, :3] // 2
    pixels[LINE:] = 0
    left = int(np.flatnonzero(solid[LINE - 4:LINE].any(0)).min())
    for row, line in enumerate(BOW):
        for column, mark in enumerate(line):
            tone = 'o+#'.find(mark)
            x = left - 6 + column
            if tone >= 0 and x >= 0:
                pixels[LINE - 4 + row, x] = (*FOAM[tone], 250)
    for x in range(left + 6, FRAME[0] - 1):
        if broken(x, 81 + seed):
            pixels[LINE, x] = (*(FOAM[1] if x < 50 else SILT[3]), 235)
        if broken(x + 7, 91 + seed) and x < 66:
            pixels[LINE + 2, x] = (*FOAM[0], 170)


def drift():
    strip = np.zeros((FRAME[1], FRAME[0] * 3, 4), np.uint8)
    for which, draw in enumerate((log, snag, capsized)):
        pixels = drawn(*FRAME)
        draw(pixels)
        in_the_flood(pixels, which)
        strip[:, which * FRAME[0]:(which + 1) * FRAME[0]] = pixels

    return Image.fromarray(strip)


if __name__ == '__main__':
    drift().save(GAME / 'sprites/lake/pd-drift-canal.png')
