"""What the years did to a bare brick wall (`sp_mason.Wall`): its broken crown with the inside of the shell
seen over it, bricks gone, the scaffold's putlog holes, stepping cracks and stains."""
import numpy as np

from sp_mason import BARE, COURSE, FACE, INSIDE, STEPS


def crowned(wall, tops):
    """broken off along `tops`, how many rows are gone at each column; the row left on top catches the sun"""
    for x, gone in enumerate(tops):
        wall.kind[:gone, x] = BARE
        if gone < wall.height and wall.kind[gone, x] != BARE:
            wall.tone[gone, x] = min(STEPS, wall.tone[gone, x] + 1.6)


def steps(points, width):
    """a broken edge from [(from column, rows gone)], flat over each brick"""
    out = np.zeros(width, int)
    for (start, gone), (end, _) in zip(points, points[1:] + [(width, 0)]):
        out[start:end] = gone

    return out


def back_wall(wall, points, end, seed=2):
    """the far side of the hollow shell, seen where the near side has gone: in the shade its left side
    throws, lit where the sun reaches past it"""
    rng = np.random.default_rng(seed)
    tops = steps(points, wall.width)
    front = np.where((wall.kind != BARE).any(axis=0), (wall.kind != BARE).argmax(axis=0), wall.height)
    left = int(np.argmin(front))
    for x in range(end):
        for y in range(tops[x], front[x]):
            course = (wall.height - 1 - y) // COURSE
            joint = (wall.height - 1 - y) % COURSE == 0 or (x + course % 2 * 3) % 6 == 0
            shade = (x - left) < 7 + (y - tops[x]) * 0.45
            tone = (2.2 if shade else 4.6) - (1.2 if joint else 0) + rng.normal(0, 0.25)
            wall.kind[y, x] = INSIDE
            wall.tone[y, x] = tone + (1.8 if y == tops[x] else 0) - (1.3 if y >= front[x] - 1 else 0)


def knocked_out(wall, spots):
    """single bricks gone: [(x, course, long)]"""
    for x, number, long in spots:
        top = wall.height - COURSE * (number + 1)
        for y in range(top, top + COURSE - 1):
            for column in range(x, x + long):
                if wall.solid(column, y):
                    wall.kind[y, column] = INSIDE
                    wall.tone[y, column] = 1.0 if y == top or column == x else 2.4

        for column in range(x, x + long):
            wall.add(column, top + COURSE - 1, 2.6)


def hollowed(wall, x, y):
    if wall.solid(x, y):
        wall.kind[y, x], wall.tone[y, x] = INSIDE, 0


def putlogs(wall, spots):
    """the square holes the builders' scaffold poles left: [(x, course)]"""
    for x, number in spots:
        top = wall.height - COURSE * (number + 1)
        for y in range(top, top + 4):
            for column in range(x, x + 4):
                hollowed(wall, column, y)

        for column in range(x, x + 4):
            wall.add(column, top + 4, 2.8)


def cracked(wall, points):
    """a crack from joint to joint through `points` [(x, y)], dark, its far edge catching the sun"""
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        count = max(abs(y1 - y0), 1)
        for i in range(count + 1):
            y = y0 + (y1 - y0) * i // count
            x = x0 + round((x1 - x0) * (i // COURSE * COURSE) / count)
            if wall.solid(x, y):
                wall.tone[y, x] = 0
                wall.kind[y, x] = FACE
                wall.add(x + 1, y, 0.9)

            if i % COURSE == 0 and i:
                before = x0 + round((x1 - x0) * ((i - 1) // COURSE * COURSE) / count)
                low, high = sorted((before, x))
                for column in range(low, high + 1):
                    if wall.solid(column, y):
                        wall.tone[y, column] = 0


def stained(wall, streaks, step=-0.9):
    """rain's dark streaks down the face: [(x, y, wide, long)]"""
    for x, y, wide, long in streaks:
        for i in range(long):
            thin = i > long * 0.6
            for column in range(x, x + max(1, wide - thin)):
                if wall.solid(column, y + i):
                    wall.add(column, y + i, step * (1 - 0.5 * i / long))


def weathered(wall, seed, size=(9, 12), depth=0.9):
    """slow changes of tone over many bricks at once, so the wall is not one flat clay"""
    rng = np.random.default_rng(seed)
    down, across = wall.height // size[1] + 2, wall.width // size[0] + 2
    seeds = rng.normal(0, depth, (down, across))
    for y in range(wall.height):
        for x in range(wall.width):
            row, column = y // COURSE * COURSE / size[1], x / size[0]
            i, j = int(row), int(column)
            a, b = row - i, column - j
            wall.tone[y, x] += (
                seeds[i, j] * (1 - a) * (1 - b) + seeds[i, j + 1] * (1 - a) * b
                + seeds[i + 1, j] * a * (1 - b) + seeds[i + 1, j + 1] * a * b
            )


def broken_under(wall, gone):
    """what burst out of its shaded side as it struck: `gone` px from each course, counted from the foot, the
    raw core showing along the break"""
    for number, deep in enumerate(gone):
        top = wall.height - COURSE * (number + 1)
        rows = range(max(0, top), min(wall.height, top + COURSE))
        for y in rows if deep else ():
            end = int(np.nonzero(wall.kind[y])[0][-1]) + 1 - deep
            wall.kind[y, end:] = BARE
            for x in range(end - 5, end):
                wall.kind[y, x] = INSIDE
                wall.tone[y, x] = (1.4 if y == top + COURSE - 1 or x == end - 3 else 2.9) + (x < end - 3) * 0.7


def struck_through(wall, holes):
    """whole bricks gone right through it, `holes` {course from the foot: (from, to) from its upper side}: the
    raw core round them, in the shade over the light and lit under it"""
    for number, (start, end) in holes.items():
        top = wall.height - COURSE * (number + 1)
        for y in range(top, top + COURSE):
            for x in range(start - 2, end + 3):
                inside = start <= x < end
                wall.kind[y, x] = BARE if inside else INSIDE
                wall.tone[y, x] = 0.8 if x < start else 5.6 if x == end else 3
