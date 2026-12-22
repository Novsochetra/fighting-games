"""How the Laterite Cut's faces were cut: down in level courses a hand high, each a shallow round of
stone, light at its brow and dark at its foot, with a broken ledge under it; a few long strokes of the
pick across them; and laterite's own pits, in beds. No row of short marks side by side: that reads as
writing. All in tones: below 0 is dark, over 0 the light on a cut's far lip."""
import numpy as np

from pd_fx_tools import wavy

LEDGE, UNDER = -1.5, 0.8


def ledge(marks, left, right, row, rng):
    """The step a course leaves under it: dark, the light on the stone below, its ends broken off."""
    rows, columns = marks.shape
    x = left + int(rng.integers(0, 14))
    while x < right:
        long = int(rng.integers(6, 26))
        last = min(x + long, right, columns)
        if 0 < row < rows - 1:
            marks[row, x:last] = LEDGE
            marks[row + 1, x + 1:last] = UNDER
        x += long + int(rng.integers(6, 28))
        row = int(np.clip(row + rng.choice((-1, 0, 0, 1)), 1, rows - 2))


def course(marks, box, rng):
    """One course right across a stance, its brow a little lighter than its foot, no two as much."""
    left, right, row, tall = box
    rows = marks.shape[0]
    own = rng.uniform(-0.3, 0.3)
    for down in range(tall):
        if row + down < rows:
            marks[row + down, left:right] += own + 0.34 - 0.68 * down / max(tall - 1, 1)
    ledge(marks, left, right, row + tall, rng)


def strokes(marks, box, rng):
    """Two to four long strokes of the pick over the courses, slanting one way, none beside its twin."""
    left, right, top, foot = box
    lean = rng.choice((-1, 1)) * rng.uniform(0.45, 0.8)
    x, row = rng.uniform(left + 4, max(right - 10, left + 5)), int(rng.integers(top, max(foot - 16, top + 1)))
    for _ in range(int(rng.integers(2, 5))):
        for step in range(int(rng.integers(8, 17))):
            at, column = row + step, round(x + lean * step)
            if 0 <= at < marks.shape[0] and left <= column < right - 1:
                marks[at, column] = -0.95
                marks[at, column + 1] = 0.7
        x += int(rng.integers(6, 11))
        row += int(rng.integers(-5, 6))


def tooled(shape, stances, tops, seed):
    """`stances` are the panels the face was cut from, `(left, right)`, each cut course by course down
    from its highest top."""
    rng = np.random.default_rng(seed)
    marks = np.zeros(shape)
    for left, right in stances:
        top = row = int(tops[left:right].min()) + int(rng.integers(4, 8))
        while row < shape[0]:
            tall = int(rng.integers(6, 11))
            course(marks, (left, right, row, tall), rng)
            row += tall
        for start in range(top, shape[0], 44):
            strokes(marks, (left, right, start, start + 44), rng)

    return marks


def pitted(shape, seed, share=0.075):
    """Laterite's worm holes: pits two or three wide, a light lip under each, thick in some beds and few
    in others."""
    rows, columns = shape
    rng = np.random.default_rng(seed)
    beds = wavy(shape, 34, 9, seed + 1)
    marks = np.zeros(shape)
    for _ in range(round(rows * columns * share)):
        row, x = int(rng.integers(0, rows - 1)), int(rng.integers(0, columns - 3))
        if beds[row, x] > rng.uniform(-0.5, 0.9):
            wide = int(rng.integers(2, 4))
            marks[row, x:x + wide] = -1.0
            marks[row + 1, x:x + wide] = 0.55

    return marks
