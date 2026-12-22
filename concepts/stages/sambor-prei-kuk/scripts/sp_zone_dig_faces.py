"""The Dig's pieces that belong to one spot of its ground: they are cut to the steps and courses they lie on.

dress/dig-prop-log-b, dig-prop-block-b, dig-prop-log-fallen-b   the second propped footing: brick over rubble, a brick
                                gone from its foot, the fig's roots over one corner, its log leaning the other way
dress/dig-spill-down|up         earth run down over the stairs at either end of the props and the drift
dress/dig-crack, dig-crack-low  a dark crack with a broken lit lip, upright and lying
dress/dig-course                a course of the old footing half buried in the floor

Run after sp_zone_dig_pieces.py: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_faces.py
"""
import numpy as np

from sp_zone_dig_draw import SHADE, block, cracked, fill, lay, lit_edges, log, root, sag, save
from sp_zone_dig_heap import BRICK, bats, fresh
from sp_zone_dig_pieces import CROWN, POST, STEP, wedge

SECOND_FACE = (184, 330)  # brick over rubble in the kit's fill (row, column), the other way up from the first footing's
# what the zone's shade does to the ground a dressing lies on (`DIG_LIGHTS` in 22-sambor-prei-kuk-dig-lights.js)
SHADED = np.array([0.9, 0.92, 0.92])


def gone(stone, at, size, random):
    """A brick fallen out of it: the core behind, no two rows of the break ending alike, the lip under it lit."""
    top, left = at
    height, width = size
    for i in range(height):
        first, last = left + int(random.integers(0, 3)), left + width - int(random.integers(0, 4))
        deep = SHADE + np.array([10, 13, 13]) * (0.4 + i / height)
        stone[top + i, first:last, :3] = deep
        stone[top + i, first + (last - first) * 2 // 3:last, :3] = deep + 9
        stone[top + i, last - 1, :3] = BRICK[1]

    stone[top + height, left:left + width, :3] = np.minimum(255, stone[top + height, left:left + width, :3] + 34)


def gripped(canvas, corner, random):
    """The fig's roots come over the right corner and down the face, each its own length."""
    y, x = corner
    for dx, long in ((-13, 13), (-6, 27), (0, 36), (4, 19)):
        root(canvas, (y + abs(dx) // 4, x + dx), long, random)


def second_prop(random):
    stone = sag(block((STEP, 40), random, crown=CROWN, at=SECOND_FACE), 12)
    gone(stone, (CROWN + STEP - 11, 9), (5, 10), random)
    stone = cracked(stone, (CROWN + 1, 15), random, 17)

    canvas = np.zeros((CROWN + STEP + POST, 48, 4))
    pole, _ = log(46, 8, 60, random)
    pole = pole[:, ::-1]
    lay(canvas, pole, (canvas.shape[0] - pole.shape[0] + 5, 44 - pole.shape[1]))

    lay(canvas, stone, (0, 4))
    wedge(canvas[:, ::-1], (canvas.shape[0] - 1, 1))
    gripped(canvas, (3, 38), random)
    fallen_stone = canvas[CROWN:CROWN + STEP, 4:44].copy()

    return canvas, fallen_stone


def second_fallen(random):
    pole, _ = log(42, 8, 5, random)
    canvas = np.zeros((pole.shape[0] + 2, 54, 4))
    lay(canvas, pole[:, ::-1], (2, 54 - pole.shape[1]))
    wedge(canvas[:, ::-1], (canvas.shape[0] - 1, 48))

    return canvas


def spill(steps, foot, width, random):
    """Fresh earth down a stair: `steps` are [column, row] of each tread's nose and `foot` the floor's row. It lies
    a hand over every nose, thins to clods on the tread it came from and runs out over the floor."""
    xs = np.arange(width)
    (first, high), (second, lower) = steps[:2]
    slope = high - 6 + (xs - first) * (lower - high) / (second - first) * 0.98
    lumps = np.repeat(random.integers(-2, 3, width // 4 + 1), 4)[:width] + np.rint(1.6 * np.sin(xs / 6.0 + 1))
    tops = np.minimum(slope + lumps, foot - np.repeat(random.integers(0, 3, width // 3 + 1), 3)[:width])
    clods = np.repeat(random.integers(0, 5, first), 2)[:first] * (np.arange(first) / first)
    tops[:first] = high - np.rint(clods)
    ground = np.full(width, foot)
    for (left, row), (right, _) in zip([(0, high)] + [(at, under) for (at, _), (_, under) in zip(steps, steps[1:])],
                                       steps):
        ground[left:right] = row

    rows = np.arange(foot + 2)[:, None]
    steps_own = rows >= ground[None]
    shape = (rows >= tops[None]) & ~steps_own
    out = fresh(shape, (40, 120), against=steps_own)
    bats(out, shape, random, 7)
    out[~shape, 3] = 0

    return out[:foot]


def crack(size, random):
    """Two pixels wide where it opened, one at its ends, its right lip lit in short runs."""
    height, width = size
    canvas = np.zeros((height, width, 4))
    x, lit = width // 2, 0
    for y in range(height):
        wide = 2 if height * 0.2 < y < height * 0.6 else 1
        canvas[y, x:x + wide] = (*(SHADE * 0.6), 255)
        lit = lit - 1 if lit else int(random.integers(2, 6)) * (random.random() < 0.3)
        if lit:
            canvas[y, x + wide] = (112, 92, 72, 190)

        if y % 3 == 2:
            x = int(np.clip(x + random.integers(-1, 2), 1, width - 4))

        if random.random() < 0.09:
            side = int(random.choice([-1, 1]))
            for reach in range(1, 4):
                if 0 <= x + side * reach < width and y + reach < height:
                    canvas[y + reach, x + side * reach] = (*(SHADE * 0.45), 210)

    return canvas


OLD_BRICK = (51, 306)  # where the kit's fill holds whole 7-row courses of the old footing's brick (row, column)


def course(random):
    """Two courses of an old footing worn level with the floor and broken off at either end."""
    height, width = 14, 48
    canvas = fill()[OLD_BRICK[0]:OLD_BRICK[0] + height, OLD_BRICK[1]:OLD_BRICK[1] + width].copy()
    for y in range(height):
        step = y // 7
        left, right = (3, 41) if step == 0 else (9, 34)
        canvas[y, :left + int(random.integers(0, 2))] = 0
        canvas[y, right - int(random.integers(0, 2)):] = 0

    worn = np.repeat(random.integers(0, 3, width // 4 + 1), 4)[:width]
    for x in range(width):
        canvas[:worn[x], x] = 0

    canvas[..., :3] *= SHADED

    return lit_edges(canvas, 20)


def main():
    random = np.random.default_rng(140)
    prop, stone = second_prop(random)
    save(prop, 'dress/dig-prop-log-b')
    save(stone, 'dress/dig-prop-block-b')
    save(second_fallen(random), 'dress/dig-prop-log-fallen-b')

    random = np.random.default_rng(84)
    save(spill([(8, 12), (24, 20), (40, 28)], 36, 68, random), 'dress/dig-spill-down')
    save(spill([(8, 12), (24, 20), (40, 28)], 36, 66, random)[:, ::-1], 'dress/dig-spill-up')

    random = np.random.default_rng(146)
    save(crack((40, 14), random), 'dress/dig-crack')
    save(crack((32, 12), random).transpose(1, 0, 2), 'dress/dig-crack-low')
    save(course(random), 'dress/dig-course')


if __name__ == '__main__':
    main()
