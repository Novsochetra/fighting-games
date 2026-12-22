"""What stands still in the Laterite Cut's nearest water, nearly black against the play: the stakes the
quarry's rafts were tied to and a block the crane let go of. Columns are the front layer's own."""
import numpy as np

TEAL = [(20, 30, 34), (28, 42, 46), (38, 56, 58), (52, 74, 72), (70, 96, 90)]
HEIGHT = 216


def leaning(pixels, foot, head, thick):
    """A stake driven aslant: lit down its left side, its sawn head paler, dark where it is wet."""
    (x0, y0), (x1, y1) = foot, head
    for row in range(y1, min(y0, HEIGHT)):
        middle = x0 + (x1 - x0) * (y0 - row) / (y0 - y1)
        for step in range(thick):
            column = round(middle - thick / 2) + step
            tone = 3 if step == 0 else 2 if step < thick * 0.45 else 1 if step < thick - 1 else 0
            pixels[row, column] = (*TEAL[max(tone - (row > y0 - 7), 0)], 255)
    for step in range(1, thick - 1):
        pixels[y1, round(x1 - thick / 2) + step] = (*TEAL[4], 255)


def slack(pixels, start, end, sag):
    """A wet rope between two spots, two strands in turn."""
    (x0, y0), (x1, y1) = start, end
    for x in range(x0, x1 + 1):
        share = (x - x0) / (x1 - x0)
        row = round(y0 + (y1 - y0) * share + sag * 4 * share * (1 - share))
        if row < HEIGHT:
            pixels[row, x] = (*TEAL[4 if x // 2 % 2 else 2], 255)
            if row + 1 < HEIGHT:
                pixels[row + 1, x] = (*TEAL[1], 255)


def mooring(pixels, left):
    """Two stakes the quarry's rafts were tied to, the near one leaning out over the water, turns of rope
    round it and the slack run on to the other."""
    slack(pixels, (left + 20, 199), (left + 62, 204), 6)
    leaning(pixels, (left + 6, 216), (left + 19, 190), 7)
    leaning(pixels, (left + 65, 216), (left + 61, 200), 5)
    for turn in range(3):
        for step in range(8):
            row, column = 197 + turn * 2 + step // 3, left + 11 - turn + step
            pixels[row, column] = (*TEAL[4 if step < 4 else 3], 255)
            pixels[row + 1, column] = (*TEAL[0], 255)
    slack(pixels, (left - 1, 211), (left + 12, 203), -1)


def snapped(pixels, left):
    """A stout stake leaning over the water, two turns of a rope left on it and its end hanging frayed, a
    short one beside it worn to a stump."""
    leaning(pixels, (left + 34, 216), (left + 14, 187), 8)
    leaning(pixels, (left + 50, 216), (left + 53, 204), 6)
    for turn in range(3):
        for step in range(9):
            row, column = 194 + turn * 2 + step // 4, left + 14 + turn + step
            pixels[row, column] = (*TEAL[4 if step < 5 else 3], 255)
            pixels[row + 1, column] = (*TEAL[0], 255)
    slack(pixels, (left + 24, 199), (left + 51, 206), 5)
    for step, row in enumerate(range(197, 210)):
        column = left + 13 - round(np.sin(step * 0.35) * 2)
        pixels[row, column] = (*TEAL[4 if step // 2 % 2 else 2], 255)
    pixels[210, left + 10:left + 14:2] = (*TEAL[3], 255)


def sunken(pixels, left, seed=5):
    """A roped block, one corner under: its wet upper edges catch the light, its foot is off the screen."""
    rng = np.random.default_rng(seed)
    wide, top, tilt = 31, 199, 0.3
    for row in range(top - 1, HEIGHT):
        for column in range(left - 4, left + wide + 8):
            x = round((column - left) + (row - top) * tilt)
            down = round((row - top) - (column - left) * tilt)
            if not 0 <= x < wide or down < 0 or down == 0 and x in (0, 1, wide - 1):
                continue
            tone = 4 if down == 0 and x % 7 != 6 else 3 if down == 1 or x < 2 else 1 if x < wide * 0.7 else 0
            tone = max(tone - (tone == 1 and rng.random() < 0.12), 0)
            if x in (8, 9, 22, 23):
                tone = 4 if (down + x) // 2 % 2 else 2
            pixels[row, column] = (*TEAL[tone], 255)
