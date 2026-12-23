"""What went down in the moat, seen across the water with `moat-isles`: a toppled column, a stump without its head and
the raiders' covered boat, all in the pale tones of that plane."""
import numpy as np
from PIL import Image

from bm_art import trimmed
from bm_kit_matter import ramp

PALE = ramp('#56797f', '#6f918f', '#8fab9d', '#b3c5a8', '#d6dcb6', '#f2f0cc')
# the boat's hull and its mat roof, no darker than the stumps round it
HULL = ramp('#64898b', '#6f9693', '#86a99c', '#a9c0a5', '#d0d9b3')
MATS = ramp('#8f9a7f', '#b3b084', '#d0c592', '#e7dcaa', '#f6f0ca')
# the barrel of mats over the boat, from and to
ROOF = (17, 46)


def covered_boat(wide=58, tall=21):
    """The raiders' boat in the haze, from its side: a long hull that lifts at both ends, a barrel of woven mats on hoops
    over its middle, a mooring pole laid along the top and a basket in the bow."""
    out = np.zeros((tall, wide, 4), np.uint8)
    paint = lambda y, x, colour: out.__setitem__((y, x), (*colour, 255))
    for x in range(ROOF[0], ROOF[1]):
        top = 3 + (min(x - ROOF[0], ROOF[1] - 1 - x) < 2) + (x in (ROOF[0], ROOF[1] - 1))
        for y in range(top, 15):
            tone = 4 if y < top + 2 else 3 if y < top + 5 else 2 if y < top + 8 else 1
            # a hoop every few columns, and the weave between them
            hoop = (x - ROOF[0]) % 7
            tone += -2 if hoop == 0 else 0 if (x + y * 2) % 4 else -1
            paint(y, x, MATS[max(0, tone)])

    for y in range(6, 15):
        for x in range(ROOF[0] - 5, ROOF[0]):
            paint(y, x, HULL[0] if x > ROOF[0] - 5 else MATS[1])

    out[5, ROOF[0] - 6:ROOF[0]] = (*MATS[3], 255)
    for x in range(6, 53):
        paint(1 if x > 30 else 2, x, MATS[2])

    for y in range(11, 15):
        out[y, 7:12] = (*MATS[3 if y == 11 else 1 + (y % 2)], 255)

    rim = [round(14 - 7 * abs((x - 28) / 29) ** 3) for x in range(wide)]
    for x in range(wide):
        foot = tall - 1 - max(0, 5 - x) - max(0, x - 52)
        for y in range(rim[x], max(rim[x] + 2, foot + 1)):
            deep = y - rim[x]
            paint(y, x, MATS[3] if deep == 0 else HULL[2] if deep == 3 and 4 < x < 53 else HULL[0] if deep > 1 else HULL[1])

    return Image.fromarray(out)


def broken_off(stump):
    """A stump with its head gone: a slanting break with the sun on it."""
    pixels = np.asarray(stump).copy()
    for x in range(pixels.shape[1]):
        top = 9 - x // 4 + (x % 5 == 2) - (x in (11, 12))
        pixels[:top, x] = 0
        if pixels[top, x, 3]:
            pixels[top:top + 2, x, :3] = PALE[5], PALE[4]

    return trimmed(Image.fromarray(pixels))


def toppled(wide=33, tall=19):
    """A column that came down on the stump of its neighbour: three drums still end to end, the upper end's round
    face to the light, the lower one in the water."""
    out = np.zeros((tall, wide, 4), np.uint8)
    for y in range(8, tall):
        for x in range(3, 14):
            out[y, x] = (*PALE[4 if x < 6 else 3 if x < 9 else 1 if x < 13 else 0], 255)

    out[8, 2:15], out[9, 2:15] = (*PALE[5], 255), (*PALE[1], 255)
    for x in range(5, wide):
        middle = 4.4 + (x - 5) * 0.36
        for y in range(max(0, round(middle - 4)), min(tall, round(middle + 4) + 1)):
            across = (y - middle) / 4
            tone = 5 if across < -0.72 else 4 if across < -0.2 else 2 if across < 0.45 else 1 if across < 0.8 else 0
            joint = (x - round((y - middle) * 0.35)) in (14, 23)
            out[y, x] = (*PALE[max(0, tone - 2 if joint else tone)], 255)

    y, x = np.mgrid[0:tall, 0:wide]
    face = np.hypot((x - 5.5) / 2.4, (y - 4.6) / 4.4)
    out[face < 1], out[face < 0.55] = (*PALE[5], 255), (*PALE[3], 255)

    return Image.fromarray(out)
