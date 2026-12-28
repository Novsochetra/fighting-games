"""What a back wall holds: openings whose heads step in course by course, their frames, the fine roots
that came through the roof, and a small water jar left in a niche. `SIZE` is a back wall's own."""
import numpy as np

SIZE = (384, 208)


def opening(place, tall=3):
    """The pixels of an opening whose head steps in block by block, as builders without arches make it."""
    left, wide, sill, head = place
    rows, columns = np.indices(SIZE[::-1])
    over = SIZE[1] - 1 - rows
    inward = np.minimum(columns - left, left + wide - 1 - columns)

    courses = wide // 4
    steps = np.clip((over - head + courses * tall + tall - 1) // tall, 0, courses)

    return (over >= sill) & (over <= head) & (inward >= steps * 2)


def edges(inside, out):
    """An opening's own frame: the head and the left jamb in shade, the sill and the right jamb lit."""
    made = out.copy()
    for axis, step, tone in ((0, 1, 7.6), (1, 1, 7), (1, -1, 5.6), (0, -1, 3.4)):
        rim = np.roll(inside, step, axis) & ~inside
        made[rim] = tone

    return made


def threads(places, seed):
    """Fine roots that found a joint in the roof and feel their way down the wall."""
    random = np.random.default_rng(seed)
    out = np.full(SIZE[::-1], np.nan)
    for x, top, long in places:
        place = float(x)
        for step in range(long):
            row, column = SIZE[1] - top + step, round(place) % SIZE[0]
            out[row, column] = 2.6 - step / long * 1.2
            if step < long * 0.4:
                out[row, (column + 1) % SIZE[0]] = 1
            place += random.choice((-1, 0, 0, 0, 1))

    return out


def jar(out, left, floor):
    """A small round water jar with a chipped neck, lit on its left."""
    shape = ('.4430.', '..32..', '.3432.', '443321', '433221', '.3221.')
    for row, line in enumerate(shape):
        for column, tone in enumerate(line):
            if tone != '.':
                out[SIZE[1] - floor - len(shape) + row, left + column] = int(tone)
