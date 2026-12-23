"""The spring under the great tree's root: it wells out of a crack over the upper tread, runs along it, falls off
its edge in a few uneven strands that break before they land, drips off the moss of the lower one, and seeps away
between two stones of the paving into the pool under them."""
import numpy as np
from PIL import Image

from bm_inks import WATERS

BEATS = 6
# the picture's upper left corner in the zone, its size
AT, SIZE = (590, 134), (72, 72)
WATER = np.asarray(WATERS['water_moat'])
# each strand as (its column, the row it leaves, the row it lands on, how wide it is, where it is in its beat)
WELL = [(652, 141, 150, 1, 0), (654, 143, 150, 1, 4)]
FALL = [(632, 153, 167, 2, 1), (630, 155, 165, 1, 5), (628, 158, 163, 1, 3)]
# along the treads it only wets the stone: (from, to, row)
FILMS = [(635, 650, 152), (620, 629, 168)]
# drops off the moss of the lower tread: (column, where in its beat)
DRIPS = [(614, 0), (609, 3)]
EDGE, FLOOR = 170, 184
# where it goes down between two stones of the paving to the pool under them: (its column, its first row, its last)
SEEP = (619, 184, 204)
# how many of its last rows a strand has come apart in
BROKEN = 6


def laid(tones, x, y, step):
    column, row = round(x) - AT[0], round(y) - AT[1]
    if 0 <= row < SIZE[1] and 0 <= column < SIZE[0]:
        tones[row, column] = step


def strand(tones, spec, beat):
    column, start, end, wide, phase = spec
    for y in range(start, end):
        run = (y - beat * 2 + phase * 5) % 12
        if end - y <= BROKEN and (y * 2 - beat * 2 + phase) % 4 > 1:
            continue

        lean = 1 if y - start > 7 and wide == 1 else 0
        for across in range(wide):
            bright = run < 3 if across == 0 else run in (4, 5)
            laid(tones, column - lean + across, y, 7 if bright else 4 if run < 8 else 3)


def splash(tones, x, y, beat):
    for i, (across, up) in enumerate(((-3, 1), (-2, 3), (0, 2), (2, 3), (3, 1), (5, 2))):
        if (beat + i * 2) % BEATS < 3:
            laid(tones, x + across, y - up - (beat + i) % 2, 7 if i % 2 else 6)

    for across in range(-3, 5):
        if (across + beat) % 3:
            laid(tones, x + across, y, 7 if (across + beat) % 2 else 6)


def film(tones, start, end, row, beat):
    for x in range(start, end):
        if (x * 2 + beat * 3) % 11 < 5:
            laid(tones, x, row, 6 if (x + beat) % 4 else 7)


def drips(tones, beat):
    """One drop at a time from each place: it swells, falls, and breaks on the root under it."""
    for column, phase in DRIPS:
        now = (beat + phase) % BEATS
        row = (EDGE, EDGE + 1, EDGE + 3, EDGE + 7, EDGE + 11)[min(now, 4)]
        if now < 5:
            laid(tones, column, row, 7)
            laid(tones, column, row - 1, 5 if now < 2 else 6)
        else:
            for across, up in ((-2, 1), (2, 2), (1, 0)):
                laid(tones, column + across, FLOOR - 2 - up, 6)


def seep(tones, beat):
    """What is left of it: a thread of wet down a joint, a glint going down that."""
    column, first, last = SEEP
    for y in range(first, last):
        run = (y - beat * 2) % 12
        laid(tones, column + (y > 193), y, 6 if run < 2 else 4 if run < 5 else 1)


def spring(beat):
    tones = np.full(SIZE[::-1], np.nan)
    seep(tones, beat)
    for spec in FILMS:
        film(tones, *spec, beat)

    for spec in (*WELL, *FALL):
        strand(tones, spec, beat)

    splash(tones, 630, 167, beat)
    drips(tones, beat)

    solid = ~np.isnan(tones)
    out = np.zeros((*tones.shape, 4), np.uint8)
    out[solid, :3] = WATER[np.clip(tones[solid].astype(int), 0, len(WATER) - 1)]
    out[solid, 3] = 255

    return Image.fromarray(out)


SPRING = {f'field-spring-{beat}': lambda beat=beat: spring(beat) for beat in range(BEATS)}
