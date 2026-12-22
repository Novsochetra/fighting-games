"""What the old canal's water and rain do about the ferry and its landings: a swamped dugout going
down with the flood, rings at the piles, the rain lit by a lamp, and the straw light that the break in
the cloud lays on the far water; and the plain woven baskets on the far bank."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_fx_tools import wavy
from pd_zone_canal_things import drawn

WET = tones('2a1f1a', '43322a', '5f4a39', '826a50', 'ab9070')
SILT = tones('6f5f43', '8a7552', 'b8ab88', 'ded6b8')


def swamped(frame):
    """A dugout awash to its rim: its dark wet inside, silt lapping in amidships, the near gunwale lit;
    it rides a row lower on every other beat, and the ring about it opens and closes."""
    width, dip = 58, frame % 2
    pixels = drawn(width, 17)
    for column in range(4, width - 4):
        along = abs(column - (width - 1) / 2) / (width / 2 - 4)
        rim = 7 + dip - round(5 * along ** 3.4)
        near = 11 + dip - round(3 * along ** 4)
        for row in range(rim, near):
            pixels[row, column] = (*WET[1 if row < rim + 2 else 0], 255)
        pixels[rim, column] = (*WET[3 if column < width * 0.6 else 2], 255)
        if along < 0.55 and near - rim > 2:
            lap = SILT[2 if (column + frame * 3) % 7 < 3 else 1]
            pixels[near - 2:near, column] = (*lap, 255)
        pixels[near, column] = (*WET[4 if (column + 2) % 13 else 3], 255)
        keel = 14 - round(6 * along ** 5)
        pixels[near + 1:keel, column] = (*WET[2 if column < width * 0.5 else 1], 255)

    for thwart in (19, 38):
        pixels[7 + dip:11 + dip, thwart:thwart + 2] = (*WET[3], 255)

    reach = (2, 4, 3, 1)[frame]
    for column in range(4 - reach, width - 4 + reach):
        if 0 <= column < width and broken(column + frame * 3, 5):
            pixels[14, column] = (*SILT[3], 190)
        if 6 < column < width - 7 and broken(column + frame * 5, 23):
            pixels[15, column] = (*SILT[3], 110)

    return picture_of(pixels)


def broken(column, seed):
    """Whether a line of foam shows at a column: strokes and gaps of every length, never a dotted rule."""
    chance = np.random.default_rng(seed)
    ends = np.cumsum(chance.integers(2, 11, 30))

    return np.searchsorted(ends, column % ends[-1], 'right') % 2 == 0


def pile_ring(frame):
    """The water parting round a pile and closing again behind it."""
    half = (5, 7, 9, 7)[frame]
    pixels = drawn(22, 5)
    for column in range(11 - half, 11 + half):
        end = abs(column - 11) / half
        pixels[2 + (1 if end < 0.7 else 0), column] = (*SILT[3], round(210 - frame * 24))
        if end < 0.55 and frame in (1, 2):
            pixels[1, column] = (*SILT[2], 120)

    return picture_of(pixels)


LIT_DROP = (255, 214, 150)
RAIN = {'size': 56, 'reach': 27, 'drops': 15, 'length': 9, 'frames': 4}


def lit_rain(frame):
    """Drops falling through a lamp's halo: warm in the middle of it, gone at its edge. They fall down
    and to the right as the storm's own do, and the frames meet end to end."""
    chance = np.random.default_rng(77)
    size, reach = RAIN['size'], RAIN['reach']
    pixels = drawn(size, size)
    starts = chance.permutation(RAIN['drops']) * size / RAIN['drops']
    for drop, start in enumerate(starts):
        column = -12 + (drop + chance.uniform(0.1, 0.9)) * (size + 8) / RAIN['drops']
        fall = (start + size * frame / RAIN['frames']) % size
        for step in range(RAIN['length']):
            row, across = int(fall + step), int(column + (fall + step) / 3)
            if not (0 <= row < size and 0 <= across < size):
                continue

            share = 1 - np.hypot(across - size / 2, row - size / 2) / reach
            if share > 0:
                pixels[row, across] = (*LIT_DROP, round(min(1, share * 2.6) * 235))

    return picture_of(pixels)


STRAW = (226, 214, 170)


def sheen(width=440, top=147, foot=178):
    """The straw break in the cloud laid on the far water under it: level strokes, close together under
    its middle and thinning to both sides and toward the eye."""
    rows = foot - top
    strokes = wavy((rows, width), 34, 0.9, 611)
    across = np.exp(-(((np.arange(width) - 120) / 130) ** 2))[None, :]
    down = np.interp(np.arange(rows), [0, 5, rows - 1], [0.4, 1, 0.05])[:, None]
    share = across * down
    out = np.zeros((216, width, 4))
    out[top:foot, :, :3] = STRAW
    out[top:foot, :, 3] = np.where(strokes > 0.66 - share * 0.95, np.round(share * 5) / 5 * 215, 0)

    return picture_of(out)


BASKET = tones('2b211a', '5c4630', '86693f', 'ab8a55', 'cfae76')


def baskets():
    """Two low baskets one in the other on the bank, woven on the slant all over, no band or mark."""
    pixels = drawn(27, 21)
    for left, top, across, tall in ((5, 1, 17, 9), (1, 8, 24, 11)):
        for row in range(tall):
            inset = round(3 * (row / tall) ** 2)
            for column in range(inset, across - inset):
                edge = column in (inset, across - inset - 1) or row == tall - 1
                weave = (column + row) % 4 // 2
                light = 1 if column < across * 0.4 else 0
                tone = 0 if edge else 1 + weave + light
                pixels[top + row, left + column] = (*BASKET[4 if row == 0 else tone], 255)

    pixels[19, 3:23] = (*BASKET[0], 120)
    pixels[20, 5:21] = (*BASKET[0], 70)

    return picture_of(pixels)
