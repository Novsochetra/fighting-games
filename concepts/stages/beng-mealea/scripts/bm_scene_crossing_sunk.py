"""What of the old causeway has gone down: a pier with a slab of its deck slid off into the water, a block
of its kerb tumbled into two courses, a column that leans with its paving still on its head, and the
length after that, awash on its own rubble."""
import numpy as np

from bm_scene_crossing_deck import BAND, band, broken, capital, paving
from bm_scene_crossing_old_road import ROOM, UNDER, WALK, WATER, finished
from bm_scene_crossing_pillars import Stones, rounded, squared, worn
from bm_scene_crossing_under import shaded_heads, shaded_water


def ashlar(stones, spot, size, tone, ink='stone', chip=None):
    """One squared stone of the old road: its lip in the sun, its right end and its foot in the shade.
    `chip` is the corner it has lost: (which side, how far)."""
    (left, top), (wide, tall) = spot, size
    for down in range(tall):
        face = np.full(wide, tone + (1.9 if down == 0 else 0.5 if down == 1 else -2 if down == tall - 1 else 0))
        face[0] += 0.8
        face[-5:] -= 1.1
        face[-1] -= 0.7
        if chip and down < chip[1]:
            gone = round((chip[1] - down) * 0.9)
            if chip[0] == 'right':
                face[wide - gone:], face[wide - gone - 2:wide - gone] = np.nan, tone - 1.6
            else:
                face[:gone], face[gone:gone + 2] = np.nan, 5.6

        stones.put(top + down, left, face, ink)


def leaning_slab(stones, high, low, thick):
    """A length of the deck from where its upper end still rests, `high`, down into the water at `low`."""
    (x0, y0), (x1, y1) = high, low
    row, column = np.mgrid[0:stones.tones.shape[0], 0:stones.tones.shape[1]]
    long = np.hypot(x1 - x0, y1 - y0)
    along = ((column - x0) * (x1 - x0) + (row - y0) * (y1 - y0)) / long
    across = ((row - y0) * (x1 - x0) - (column - x0) * (y1 - y0)) / long
    inside = (across >= 0) & (across < thick) & (along >= 0) & (along <= long)
    # what it lost as it came down: its upper corner, and a bite out of each of its long sides
    inside &= along + across * 0.8 > 4
    for at, side, wide in ((long * 0.52, thick, 2.6), (long * 0.7, 0, 2.2)):
        inside &= np.hypot(along - at, across - side) > wide

    # its left side looks up at the sun; the third of it that hangs over is in its own shade
    tone = np.interp(across, (0, 0.9, 1, thick * 0.34, thick * 0.36, thick - 2.8, thick - 2.7, thick - 1), (0, 0, 2, 2.4, 3.6, 4.4, 6, 6.6))
    tone = np.where(along < 6.2, np.maximum(tone, 5.4 - across * 0.12), tone)
    # one moulding along it, worn away where it broke: a row of joints across would read as rungs
    moulded = (along > 8) & (np.abs(along - long * 0.58) > 4)
    for low, high, step in ((0.44, 0.54, 2.2), (0.54, 0.64, 5.4)):
        tone = np.where(moulded & (across >= thick * low) & (across < thick * high), step, tone)

    stones.tones[inside], stones.ink[inside] = tone[inside], 0


def sunk_block():
    """Two courses of the kerb, the upper one pushed off the lower, a stone fallen before them."""
    stones = Stones(32 + ROOM * 6, WALK + 8 + WATER + UNDER)
    left = ROOM * 3
    ashlar(stones, (left - 3, WALK + 9), (17, 31), 3.2)
    ashlar(stones, (left + 13, WALK + 10), (15, 30), 2.7, 'odd')
    ashlar(stones, (left - 1, WALK), (13, 9), 3.8, chip=('left', 3))
    ashlar(stones, (left + 12, WALK), (22, 10), 4.2)
    # the moulding of its lip goes on over the joint
    for start, wide in ((left, 11), (left + 13, 19)):
        stones.put(WALK + 4, start, np.full(wide, 2.2))
        stones.put(WALK + 5, start, np.full(wide, 4.6))

    worn(stones, (left - 3, WALK + 6, left + 34, WALK + 30), 9)
    ashlar(stones, (left + 27, WALK + 15), (13, 22), 3.4, chip=('right', 5))

    return finished(stones, 8, 31, ((7, 17, 4), (35, 47, 4)), ((39, 4),), nearer=-2)


def tipped():
    """It has gone over to the right as far as its own weight let it; its paving stone lies level still."""
    rise = 16
    foot = WALK + rise + WATER + UNDER
    stones = Stones(24 + ROOM * 6, foot)
    middle = ROOM * 3 + 12
    for row in range(WALK + 12, foot):
        x = middle + 2 - round((row - WALK - 12) * 0.46)
        joint = (row - WALK) % 13
        stones.put(row, x - 8, rounded(8, 0.7 if joint == 9 else -1.6 if joint == 8 else 0))

    worn(stones, (ROOM, WALK + 12, ROOM * 3 + 26, foot), 19)
    stones.add(slice(WALK + 12, WALK + 15), slice(None), -1.0)
    capital(stones, middle + 1, WALK + 6, ((12, 3), (10, 3)))
    paving(stones, (ROOM * 3 - 1, ROOM * 3 + 25), WALK, np.random.default_rng(8))

    return finished(stones, rise, 19, ((8, 18, 4),), ((11, 5), (31, 4)), nearer=-2)


def last_head():
    """A pier by itself. What it carried on its far side leans off it into the water."""
    rise, left = 24, ROOM * 6
    foot, span = WALK + rise + WATER + UNDER, (left, left + 34)
    stones, random = Stones(34 + left * 2, foot), np.random.default_rng(23)
    squared(stones, left + 14, WALK + 17, foot)
    stones.add(slice(WALK + 17, WALK + 20), slice(None), -1.0)
    capital(stones, left + 14, WALK + 12, ((13, 3), (11, 2)))
    shaded_heads(stones, WALK + 12, left + 14, 14)
    band(stones, span, WALK)
    paving(stones, span, WALK, random)
    broken(stones, 'right', span, WALK, random)
    leaning_slab(stones, (left + 34, WALK + 6), (left + 52, foot - 10), 11)

    return finished(stones, rise, 23, ((20, 28, 3), (53, 60, 4)), ((24, 6),), nearer=-1)


def rubble(stones, places, line):
    """What a deck that has come down lies on: broken stones in its shade, (left edge, how long, how far
    they stand out of the water)."""
    for number, (x, wide, tall) in enumerate(places):
        ashlar(stones, (x, line - tall), (wide, tall + 14), (3.1, 2.5, 3.5)[number % 3], chip=(('left', 'right')[number % 2], 2 + number % 3))


def sunk_length():
    """The length that column carried: down whole on two stones, its paving a step out of the water and its lit
    lip one line from end to end, so the step to it is seen from the raft. It lies where the raft's boards
    come to rest before it: nobody lands on stone he cannot see."""
    rise, wide = 8, 40
    foot = WALK + rise + WATER + UNDER
    left, random = ROOM * 3, np.random.default_rng(6)
    stones = Stones(wide + left * 2, foot)
    line, (start, stop) = WALK + rise + WATER, (left - 5, left + 45)
    rubble(stones, [(left + x, own, tall) for x, own, tall in ((4, 16, 9), (24, 17, 8))], line)
    for middle in (left + 12, left + 32):
        shaded_heads(stones, WALK + 9, middle, 9)

    for down, (inset, tone) in enumerate(BAND):
        stones.put(WALK + 6 + down, start + inset, np.full(stop - start - inset * 2, tone + 0.4), 'odd')

    paving(stones, (start, stop), WALK, random, 'odd')
    broken(stones, 'left', (start, stop), WALK, random)
    # where it broke as it came down: under the lip, which is one line from end to end
    for down in range(4, 12):
        stones.put(WALK + down, left + 28 + down // 4, (1.2, 4.0), 'odd')

    lip = np.flatnonzero(~np.isnan(stones.tones[WALK]))
    stones.tones[WALK, lip], stones.tones[WALK + 1, lip] = 6.6, 5.7

    return shaded_water(finished(stones, rise, 27, ((44, 50, 3),), ((46, 5),), nearer=2), line + 2, (left, left + 44), 9)
