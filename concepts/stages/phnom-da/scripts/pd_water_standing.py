"""Where one zone's flood goes down to the next one's in short falls (`src/data/missions/flood-falls.js`),
a wave stands at the foot of each: `fx/flood-standing.png`, four frames side by side, the water going to
the right in the first row and to the left in the second. The dark tongue lies before the wave, its crest
curls back over it, and its foam comes down the water toward the viewer, in fewer and fewer pieces.

    ~/flux3-env/bin/python pd_water_standing.py
"""
import numpy as np

from pd_art import save
from pd_fx_tools import picture

WIDE, TALL, FRAMES = 44, 48, 4
# the crest's own column and row in a frame
CREST, LINE = 24, 10
FOAM, PALE, GREY, DUSK, GLASS = (236, 238, 227), (207, 213, 201), (167, 174, 159), (121, 128, 111), (66, 70, 57)
# how far the wave's line drifts with the water as it nears the viewer, and how far down it is seen
DRIFT, REACH = 0.3, 34
# its heaps of foam: rows under the crest, how far off the wave's line, half as wide, how tall
LUMPS = ((-4, -2, 4, 4), (-2, 3, 5, 4), (-1, -6, 3, 2), (1, -1, 6, 3), (3, 4, 4, 3), (6, -1, 4, 3), (8, 3, 3, 2),
         (11, 0, 4, 2), (13, 4, 2, 2), (16, 1, 3, 2), (20, 3, 3, 1), (22, 0, 2, 1), (26, 2, 2, 1), (30, 0, 2, 1))
SPRAY = ((-7, 5, 0), (-3, 8, 2), (2, 6, 1), (5, 4, 3), (-10, 3, 1), (0, 3, 0))


def beat(frame, along, *waves):
    """A wobble that comes round in four frames."""
    turn = 2 * np.pi * frame / FRAMES

    return sum(size * np.sin(along * pace + turn * way + start) for size, pace, way, start in waves)


def put(out, row, column, colour, alpha=255):
    if 0 <= row < TALL and 0 <= column < WIDE:
        out[row, column] = (*colour, alpha)


def middle_of(down, frame):
    """The wave's line `down` rows under its crest."""
    return CREST + down * DRIFT + beat(frame, down, (0.8, 0.5, 1, 0.4))


def tongue(out, frame):
    """Smooth dark water going under the wave, in level strokes."""
    for down in range(1, REACH - 8):
        end = int(middle_of(down, frame)) - 2
        long = round(9 - down * 0.16 + beat(frame, down, (2, 2.4, 0, 0), (1, 1.1, 1, 1)))
        for back in range(max(0, long)):
            put(out, LINE + down, end - back, GLASS, max(0, 104 - down * 3 - back * 7))


def lump(out, spec, frame, turn):
    """One heap of foam, round, lit on top and grey underneath; each breathes on its own beat."""
    down, aside, half, tall = spec
    half += (0, 0.7, 0.4, -0.5)[(frame + turn) % FRAMES]
    aside += (0, 0, 1, 1)[(frame + turn * 3) % FRAMES]
    tones = (FOAM, PALE, GREY) if down < 9 else (PALE, GREY, GREY) if down < 20 else (GREY, GREY, DUSK)
    for row in range(tall):
        away = (row + 0.5) / tall * 2 - 1
        wide = half * np.sqrt(1 - (away * 0.86) ** 2)
        left, right = round(CREST + down * DRIFT + aside - wide), round(CREST + down * DRIFT + aside + wide)
        for column in range(left, right + 1):
            lit = row / tall + (column - left) / max(1, right - left) * 0.45
            put(out, LINE + down + row, column, tones[0 if lit < 0.42 else 1 if lit < 0.82 else 2])


def wake(out, frame):
    """Scraps of foam the water carries off from it, a frame's step at a time."""
    for lane in range(8):
        down = 2 + lane * 3 + lane % 2
        at = (lane * 5 + frame * 2) % 8
        start = int(middle_of(down, frame)) + 5 + at
        for step in range(5 - at // 3):
            put(out, LINE + down, start + step, PALE if step and at < 5 and down < 14 else GREY, 200 - at * 18 - down * 3)


def spray(out, frame):
    for column, up, start in SPRAY:
        age = (start + frame) % FRAMES
        if age < 3:
            put(out, LINE - up - (1, 2, 0)[age], CREST + column + age - 1, FOAM if age < 2 else PALE)


def standing(frame):
    out = np.zeros((TALL, WIDE, 4))
    tongue(out, frame)
    wake(out, frame)
    for turn, spec in reversed(list(enumerate(LUMPS))):
        lump(out, spec, frame, turn)
    spray(out, frame)

    return out


def sheet():
    right = np.concatenate([standing(frame) for frame in range(FRAMES)], axis=1)
    left = np.concatenate([standing(frame)[:, ::-1] for frame in range(FRAMES)], axis=1)

    return picture(np.concatenate([right, left]))


if __name__ == '__main__':
    save(sheet(), 'fx/flood-standing.png')
