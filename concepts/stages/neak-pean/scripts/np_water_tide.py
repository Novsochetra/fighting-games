"""The water that carries the raft up the old well, from rework/w-tide: its torn line, the dabs of light on it,
and under them the painter's dark patches and shafts, denser toward the foot. The three painted looks go over
into one another by way of the tones between them, so the deep of it stirs and does not jump."""
import numpy as np
from PIL import Image

from np_art import painting, save
from np_spray import REWORK
from np_water_ring import light_of

SIZE = (384, 80)
# the picture's row on the water's line; the row each painted look has its line on
LINE, LINES = 6, (10, 92, 176)
# the light of the painter's inks, and what they are in the dim well, from its deep to the foam
INKS = (59, 70, 84, 97, 112, 130, 150, 178, 212)
TONES = ((17, 40, 41), (20, 46, 46), (24, 53, 51), (30, 63, 57), (38, 75, 66), (48, 89, 75), (61, 104, 86),
         (88, 130, 108), (124, 158, 132))
FOAM = 7
# how much is left of what lies in it, row by row: enough of the raft's jars, and less of the wall the deeper it is
THICK = ((0, 0.62), (4, 0.5), (12, 0.6), (24, 0.72), (46, 0.86), (79, 0.95))
# from this many rows under the line on a bubble is only a glint, and the looks go over by tones
GLINT, STIRS = 4, 8

# the part of it that stands in the well's head; how much of the water is left there, row by row, how much of
# the rest comes back at its sides, and how far that reaches in, six rows at a time
COLUMN, CLEAR = (18, 0, 126, 80), ((6, 0.85), (20, 0.66), (50, 0.72), (79, 0.8))
ROUND, UNEVEN = ((0, 1), (3, 0.7), (8, 0.3), (15, 0)), (0, 2, 1, 3, 1, 0, 2, 4, 1, 2, 0)
LOOKS = 6


def inks():
    """Each painted look as the numbers of its inks, -1 where it is clear."""
    whole = np.asarray(painting(REWORK / 'w-tide.png', width=SIZE[0], colours=24))
    light = light_of(whole[..., :3].astype(float))
    ink = np.where(whole[..., 3] > 0, np.abs(light[..., None] - np.array(INKS)).argmin(-1), -1)
    # the painting's own edge, a column at each side
    ink[:, 0], ink[:, -1] = ink[:, 1], ink[:, -2]

    return [with_foot(ink[line - LINE : line - LINE + SIZE[1]]) for line in LINES]


def with_foot(ink):
    """A look is a few rows short of the picture: its last whole row goes on, and that is in the dark."""
    whole = np.flatnonzero((ink >= 0).all(1))[-1] - 1
    ink[whole:] = ink[whole]
    deep = np.arange(SIZE[1])[:, None] > LINE + GLINT

    return np.where(deep & (ink >= FOAM), FOAM - 2, ink)


def look_of(look, painted):
    """The painter's looks at 0, 2 and 4, and what lies half way between each two of them."""
    one, after = painted[look // 2], painted[(look // 2 + 1) % len(painted)]
    if look % 2 == 0:
        return one

    return np.where(np.arange(SIZE[1])[:, None] < LINE + STIRS, one, (one + after + 1) // 2)


def coloured(ink):
    pixels = np.zeros((*ink.shape, 4), float)
    pixels[..., :3] = np.array(TONES)[ink]
    under = np.arange(SIZE[1]) - LINE
    pixels[..., 3] = 255 * np.interp(under, *zip(*THICK))[:, None]
    pixels[ink >= FOAM, 3] = 235
    pixels[ink < 0] = 0

    return pixels


def column(tide):
    """The same water inside the stone drum of the well's head: clear enough there that the drum's mossy inside
    is seen through it, and darker toward its two sides, as the drum is round."""
    left, top, right, foot = COLUMN
    pixels = tide[top:foot, left:right].copy()
    tall, wide = pixels.shape[:2]
    rows, columns = np.arange(tall)[:, None], np.arange(wide)[None]
    side = np.minimum(columns, wide - 1 - columns) - np.array(UNEVEN)[rows // 6 % len(UNEVEN)]
    clear = np.interp(rows, *zip(*CLEAR))
    pixels[..., 3] *= np.where(rows < LINE, 1, clear + (1 - clear) * np.interp(side, *zip(*ROUND)))
    pixels[LINE:, :, :3] *= np.interp(side, (0, 3, 8, 15), (0.66, 0.78, 0.9, 1))[LINE:, :, None]

    return pixels


def build():
    painted = inks()
    for look in range(LOOKS):
        tide = coloured(look_of(look, painted))
        for name, pixels in (('tide', tide), ('column', column(tide))):
            save(Image.fromarray(pixels.round().astype(np.uint8)), f'ride/np-{name}-{look}.png')
