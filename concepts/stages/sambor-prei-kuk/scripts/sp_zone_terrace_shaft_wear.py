"""What the years did to the wall the last hoist rises along (sp_zone_terrace_shaft.py): the crack that steps down its
joints, the holes its builders' poles stood in, the drain, its face come away from the core, and where it was mended.
"""
import numpy as np

from sp_zone_terrace_growth import along
from sp_zone_terrace_shaft_bond import ROWS, WIDTH, brick
from sp_zone_terrace_shaft_growth import cushion, sprig


def cracked(shaft, points, wide=2):
    """a crack down the wall's joints, a brick along and a course down by turns, widest where it opened first: slate in
    it, and the lip across from the light catching it"""
    path = list(along(points))
    for i, (x, y) in enumerate(path):
        across = max(1, round(wide * (1 - i / len(path)) + 0.5 + 0.8 * np.sin(i / 4.3) * np.sin(i / 9.1)))
        level = i + 1 < len(path) and path[i + 1][1] == y
        for j in range(across):
            shaft.put(x + (0 if level else j), y + (j if level else 0), 0.4 + (j == across - 1) * 0.5, 'core')

        shaft.add(x + (0 if level else across), y + (across if level else 0), 2.0)
        shaft.add(x - (0 if level else 1), y - (1 if level else 0), -0.9)


def putlogs(shaft, places):
    """the square holes the scaffold's poles were let into: a lintel brick over each, deep shade under it, its sill lit;
    in some a stub of the pole is left, in some a fern has seeded itself"""
    for x, y, kind in places:
        light = shaft.light(x, y) * 9
        for row in range(7):
            for column in range(7):
                step = 0.2 if row < 2 or column < 1 else 0.8 if row < 4 or column < 3 else 1.6
                shaft.put(x + column, y + row, step, 'core')

        for column in range(-2, 9):
            shaft.put(x + column, y - 1, light - 2.6, 'fine')
            shaft.put(x + column, y - 2, light - 0.4, 'fine')
            shaft.put(x + column, y - 3, light + 1.3 - (column == 8) * 3, 'fine')
            if 0 <= column < 7:
                shaft.put(x + column, y + 7, light + 1.6, 'fine')

        if kind == 'stub':
            stub(shaft, x + 1, y + 2, light)

        if kind == 'fern':
            sprig(shaft, x + 3, y + 5)


def stub(shaft, x, y, light):
    for row in range(5):
        for column in range(6):
            step = light + (1.6 if row == 0 else 0.4 if row < 3 else -1.6) - (column == 5) * 1.4
            shaft.put(x + column, y + row, step, 'ochre' if (column + row) % 4 else 'laterite')


def drained(shaft, x, y, long=96):
    """a stone spout let into the wall, the wet it leaves down the stones under it, and moss on every ledge it runs over"""
    rng = shaft.rng
    for row in range(long):
        share = row / long
        half = 2 + round(2.5 * share + 1.2 * np.sin(row / 7.0))
        for column in range(-half, half + 1):
            if rng.random() < 1.05 - share * 0.75:
                shaft.add(x + 5 + column, y + 7 + row, -1.1)

    ledges = [row for row in range(y + 7, y + 7 + long) if shaft.solid[row, x + 5] and shaft.step[row, x + 5] < shaft.step[row - 1, x + 5] - 1]
    for row in ledges[:1]:
        cushion(shaft, x + 6 - int(rng.integers(4, 9)), row, int(rng.integers(8, 14)))

    light = shaft.light(x, y) * 9
    for row, (out, step) in enumerate(((0, 2.8), (0, 1.4), (1, 0.2), (1, -0.8), (2, -2.0), (3, -3.6))):
        for column in range(out, 12 - out):
            shaft.put(x + column, y + row, step + light - column * 0.12, 'pale')

    for row in (2, 3):
        for column in range(4, 8):
            shaft.put(x + column, y + row, 0.3, 'core')


def patched(shaft, middle, reach, seed=12):
    """where the wall once fell and was filled again with what lay about: stones of other walls, laterite, bricks set on
    their edge, no course of it running on from the old ones"""
    (x0, y0), (across, down) = middle, reach
    rng, y = np.random.default_rng(seed), y0 - down
    while y < y0 + down:
        tall = int(rng.integers(8, 14))
        half = across * np.sqrt(max(0.12, 1 - ((y + tall / 2 - y0) / down) ** 2)) + rng.uniform(-6, 6)
        x, end = round(x0 - half), x0 + half + rng.uniform(-8, 8)
        while x < end:
            x += mended(shaft, (x, y, tall), ('pale', 'laterite', 'pale', 'fine', 'edge')[int(rng.integers(0, 5))], rng)

        y += tall


def mended(shaft, spot, kind, rng):
    x, y, tall = spot
    light = shaft.light(min(WIDTH - 1, max(0, x)), min(ROWS - 1, y)) * 9 + rng.normal(0.2, 0.6)
    if kind == 'edge':
        count = int(rng.integers(2, 5))
        for i in range(count):
            brick(shaft, (x + i * 5, y, 5, tall), 'fine', float(np.clip(light + rng.normal(0, 0.6), 1, 8)))

        return count * 5

    long = int(rng.integers(11, 26))
    brick(shaft, (x, y, long, tall), kind, float(np.clip(light, 1, 8)), pores=0.09 if kind == 'laterite' else 0.04)

    return long


def broken_face(shaft, spots, seed=15):
    """where the face has come away and the core shows: `spots` (x, y, across, down), whole bricks at a time, set in"""
    rng = np.random.default_rng(seed)
    gone = np.zeros((ROWS, WIDTH), bool)
    for x, y, across, down in spots:
        for row in range(y - down, y + down, 7):
            half = across * np.sqrt(max(0.05, 1 - ((row - y) / down) ** 2)) + rng.uniform(-6, 6)
            aside = rng.uniform(-5, 5)
            gone[max(0, row):row + 7, max(0, int(x + aside - half)):min(WIDTH, int(x + aside + half))] = True

    core = np.zeros_like(gone)
    for y in range(0, ROWS, 7):
        x = 0
        while x < WIDTH:
            long = int(rng.integers(9, 17))
            if gone[min(ROWS - 1, y + 3), min(WIDTH - 1, x + long // 2)]:
                light = shaft.light(min(WIDTH - 1, x + long // 2), y) * 9
                brick(shaft, (x, y, long, 7), 'core', float(np.clip(light * 0.72 - 0.8 + rng.normal(0, 0.5), 0.8, 6)))
                core[y:y + 7, x:x + long] = True

            x += long

    for reach, by in ((1, 2.4), (2, 1.6), (3, 0.9)):
        over = core & ~np.pad(core, ((reach, 0), (0, 0)))[:-reach]
        beside = core & ~np.pad(core, ((0, 0), (reach, 0)))[:, :-reach]
        shaft.step[over] -= by
        shaft.step[beside] -= by * 0.6
