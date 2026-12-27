"""Earth that is thrown about, painted by PixelLab (`pixellab/mound`, `mound-burst`, `bed-fall`): the heap that goes along over a
raider under the dry stream (`pkMound`), that heap broken open as he comes up (`pkMoundBurst`), and what a hero throws up who falls on the
lake's bed (`pkBedBurst`). A burst lies in three layers, each painted by itself: the dust, the heap, and the clods, which are only carried
along their arcs here. The two large clods and what is left of the heap crumble where they lie, one after another.

    ~/flux3-env/bin/python pk_pixellab_earth.py
"""
import numpy as np

from pk_pixellab_strips import DUST, coloured, inks, laid, packed, painted, without_specks
from pk_wall_painted_cut import solid

TICKS = 2
# the raw heap is cut at the row its foot is flat on
CRAWLS, HEAP = 8, (4, 20, 76, 46)
# the heap was painted redder than the bed it comes up out of
CLAY = inks('#3a1a14', '#522519', '#602c1d', '#703421', '#813d24', '#954a2b', '#af5d32', '#b66b38')
SOIL = inks('#33190f', '#4b2617', '#5a2e1c', '#6a3823', '#784329', '#885030', '#9c6239', '#ad7443')
STREAM = inks('#6e432b', '#875637', '#a06d47', '#b58457', '#caa06d', '#dfbb86')
BED = inks('#a4744a', '#bd8a55', '#d3a669', '#e6be84', '#f1d19a', '#f9e3b9')
MUD = inks('#5c3d29', '#6d4b31', '#7b5537', '#865e3a', '#976b42', '#a87848', '#bd8a50', '#d09b5b')
SPECK, LIE = 6, 13
# a clod that breaks was painted over the middle of its canvas, on this row; of its last three crumbs two are left
MIDDLE, BREAKS_ON = 20, 21
FEWER = 'fewer'

# the size of a frame, and the row the ground is on
OPEN, OPEN_FOOT = (112, 72), 71
FALL, FALL_FOOT = (112, 56), 53
BREAKS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 12, 12, 12)
# the last lump of the heap: from where to where it lies, and what is there in its place in the pictures from this one on
LAST_LUMP, GOES, LUMP_GOES = (38, 48), 13, ('clod-breaks-3', FEWER)
# what is left of the plume lies down like the dust of the bed: each picture with the row its ground is on
PLUME = [(f'mound-burst/plume-{i}', 70) for i in (0, 1, 2, 2, 3, 4, 4, 5, 6, 7, 8)] + [(f'bed-fall/down-{i}', 46) for i in (7, 9, 11, 12)]
SETTLES = ('up-0', 'up-1', 'up-2', 'up-3', 'up-4', *(f'down-{i}' for i in range(2, 13)))

# a clod's pictures (each with its box where a sheet holds more), where it leaps from, how fast, and how it falls, in px and ticks; and
# what it goes through once it has come down, by the pictures since then: until the first of these it lies as it fell
CLOD = [(f'mound-burst/clod-{(i + 3) % 8}', None) for i in range(8)]
LUMP = [(f'mound-burst/lump-{i}', None) for i in range(8)]
CRUMB, BIT = [('mound-burst/crumbs', (29, 112, 37, 118))], [('mound-burst/crumbs', (83, 114, 88, 118))]
CHIP, SPLINTER = [('mound-burst/lumps', (76, 114, 83, 118))], [('mound-burst/crumbs', (89, 114, 93, 118))]
FALLS, GONE = 0.5, None
THROWN = [
    (CLOD, (-5, -14), (-1.5, -4.3), FALLS, {1: 'clod-breaks-1', 2: 'clod-breaks-2', 3: 'clod-breaks-3', 4: 'clod-breaks-4', 5: FEWER}),
    (LUMP, (5, -14), (1.05, -4.8), FALLS, {1: 'lump-breaks-1', 2: 'lump-breaks-2', 3: 'lump-breaks-3', 4: 'lump-breaks-4'}),
    (CRUMB, (8, -12), (2.1, -3.6), FALLS, {6: GONE}),
    (BIT, (-9, -10), (-2.4, -3.2), FALLS, {6: GONE}),
    (BIT, (1, -16), (-0.35, -4.0), FALLS, {4: GONE}),
]
KNOCKED_UP = [
    (CRUMB, (-9, -4), (-1.1, -3.4), 0.32),
    (CHIP, (14, -4), (1.0, -3.9), 0.32),
    (SPLINTER, (22, -3), (1.5, -2.6), 0.32),
    (CHIP, (-20, -3), (-1.3, -2.2), 0.32),
    (BIT, (2, -6), (0.3, -4.2), 0.32),
    (SPLINTER, (-14, -4), (-0.5, -3.0), 0.32),
]


def step(name, box, inks_of, becomes=None):
    return coloured(without_specks(painted(name, box), SPECK), inks_of, becomes)


def canvas(size, foot, wide, row):
    """The box of a raw picture `wide` px wide, its ground on `row`, that a frame shows of it, middle on middle."""
    left, top = (wide - size[0]) // 2, row - foot

    return left, top, left + size[0], top + size[1]


def pose(pictures, turn, tones):
    name, box = pictures[turn % len(pictures)]
    piece = coloured(painted(name, box), CLAY, tones)
    rows, columns = np.where(solid(piece))
    piece = piece[rows.min():rows.max() + 1, columns.min():columns.max() + 1]

    return piece[:, ::-1] if len(pictures) == 1 and turn % 2 else piece


def broken(name, tones):
    piece = coloured(painted(f'mound-burst/{"clod-breaks-4" if name == FEWER else name}'), CLAY, tones)[:BREAKS_ON + 1]
    if name == FEWER:
        piece[:, MIDDLE + 3:] = 0

    return piece


def lay_broken(frame, foot, middle, name, tones):
    piece = broken(name, tones)
    rows, left = slice(foot + 1 - len(piece), foot + 1), middle - MIDDLE
    frame[rows, left:left + piece.shape[1]] = laid(frame[rows, left:left + piece.shape[1]], piece)


def carried(frame, foot, thrown, tones, number):
    """Each piece on its arc, and what becomes of it where it came down."""
    for pictures, (x, y), (across, up), falls, *then in thrown:
        lands = next(tick for tick in range(4, 99) if y + up * tick + falls * tick * tick / 2 > -2)
        tick = min(number * TICKS, lands)
        came_to = [name for since, name in (then or [{}])[0].items() if number + -lands // TICKS >= since]
        if came_to:
            if came_to[-1] != GONE:
                lay_broken(frame, foot, round(frame.shape[1] / 2 + x + across * tick), came_to[-1], tones)
            continue

        piece = pose(pictures, tick // 3, tones)
        high, wide = piece.shape[:2]
        left = round(frame.shape[1] / 2 + x + across * tick - wide / 2)
        top = foot + 1 - high if tick == lands else min(foot + 1 - high, round(foot + y + up * tick + falls * tick * tick / 2 - high / 2))
        if top < 0:
            raise SystemExit(f'a piece leaves the frame: {top}')
        frame[top:top + high, left:left + wide] = laid(frame[top:top + high, left:left + wide], piece)

    return frame


def heap_at(number):
    if number == len(BREAKS):
        return np.zeros((*OPEN[::-1], 4))

    heap = step(f'mound-burst/heap-{BREAKS[number]}', canvas(OPEN, OPEN_FOOT, 96, 46), CLAY, SOIL)
    if number >= GOES:
        heap[:, slice(*LAST_LUMP)] = 0
        lay_broken(heap, OPEN_FOOT, sum(LAST_LUMP) // 2, LUMP_GOES[number - GOES], SOIL)

    return heap


def opened(number):
    heap = heap_at(number)
    if number < len(PLUME):
        name, row = PLUME[number]
        plume = step(name, canvas(OPEN, OPEN_FOOT, 96, row), DUST, STREAM)
        heap = laid(plume[:, ::-1], heap)

    return carried(heap, OPEN_FOOT, THROWN, SOIL, number) if number else heap


def fallen(number):
    """The smallest pieces are the first to be gone."""
    dust = step(f'bed-fall/{SETTLES[number]}', canvas(FALL, FALL_FOOT, 96, 46), DUST, BED)
    left = KNOCKED_UP[:len(KNOCKED_UP) - max(0, number - LIE)]

    return carried(dust, FALL_FOOT, left, MUD, number) if number else dust


if __name__ == '__main__':
    packed('pkMound', [step(f'mound/crawl-{i}', HEAP, CLAY, SOIL) for i in range(CRAWLS)])
    packed('pkMoundBurst', [opened(number) for number in range(len(BREAKS) + 1)])
    packed('pkBedBurst', [fallen(number) for number in range(len(SETTLES))])
