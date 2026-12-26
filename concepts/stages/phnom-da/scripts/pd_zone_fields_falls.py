"""The sluice's falls, out of a painted wall of falling water (`k2-fall-water`, from Phnom Kulen's sheets): its white
threads kept at their own width and half their length, its body turned to the flood's silt, its edges let go."""
import numpy as np

from pd_art import RAW, painting
from pd_zone_fields_tools import picture

WATER = RAW / 'phnom-kulen/k2-fall-water_00001_.png'
# the flood's silt from its shade to the sky's light on it
SILT = np.array(((124, 112, 86), (141, 128, 99), (166, 152, 121), (196, 186, 158), (239, 238, 226)))
STEPS_OF_LIGHT = (184, 198, 222, 246)
TALL = 36
# the first of the painting's rows, halved, and between which rows of the tile one thread ends in another
FIRST, JOINS = 22, range(20, 35)
# each fall's first column in the painting, from one dark gap between its threads to another
COLUMNS = {16: 1, 20: 18, 24: 16, 32: 60}
CREST = slice(2, 11)


def silty(wide):
    """The painting's tones there, 0 the dark between two threads to 4 the white of one."""
    values = np.asarray(painting(str(WATER), None, 8, keyed=False).convert('RGB')).astype(float)
    columns = slice(COLUMNS[wide], COLUMNS[wide] + wide)

    return np.digitize(values[:, columns] @ (0.3, 0.59, 0.11), STEPS_OF_LIGHT)


def coloured(tones, solid):
    return picture(np.dstack([SILT[tones], solid * 255]).astype(np.uint8))


def fall(wide):
    """One tile that runs down over itself: every thread ends in another as light, so that no row shows where."""
    tones = silty(wide)[::2]
    out = tones[FIRST:FIRST + TALL].copy()
    for x in range(wide):
        jump = [abs(int(tones[FIRST + y - 1, x]) - int(tones[FIRST + y - TALL, x])) for y in JOINS]
        best = np.flatnonzero(np.array(jump) == min(jump))
        join = JOINS[best[x * 7 % len(best)]]
        out[join:, x] = tones[FIRST + join - TALL:FIRST, x]

    edge = np.minimum(np.arange(wide), np.arange(wide)[::-1])
    solid = (edge > 2) | (out > 3 - edge)

    return coloured(out, solid)


def crest(wide):
    """Where the water bends over its edge: white, let down in fingers onto the threads they run into."""
    tones = silty(wide)[CREST]
    fingers = np.cumprod(tones >= 3, axis=0).astype(bool)

    return coloured(tones, fingers)
