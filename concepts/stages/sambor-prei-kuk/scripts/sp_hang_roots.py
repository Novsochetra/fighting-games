"""Roots let down from under a stone (`hang-root`, `hang-fig`, `fall-fig`): a mat of bowed root and knuckles that
grips the stone, two to four cords that part from it, each on a path of its own with clear holes between
them and a tapered tip, and a few hairs off their sides. Every picture grows from the dice of its own name.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_hang_roots.py     writes these pictures, nothing else
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice, write

# lit side, body, shade, and the thin line of shade a thick cord throws beside it
GREY = [(190, 188, 160), (146, 146, 122), (98, 106, 94), (52, 66, 68)]
PALE = [(200, 206, 184), (150, 160, 140), (92, 108, 100), (50, 68, 72)]
# the row the mat runs along, on the stone's lower edge: the rows over it lie on the stone
MAT = 5


def dot(values, x, y, colour):
    if 0 <= x < values.shape[1] and 0 <= y < values.shape[0]:
        values[y, x] = (*colour, 255)


def bar(values, x, y, wide, tones):
    """one row of a cord: lit on its left, shaded on its right"""
    if wide == 1:
        dot(values, x, y, tones[1])

        return

    marks = [0, 2] if wide == 2 else [0, *[1] * (wide - 2), 2]
    for i, mark in enumerate(marks):
        dot(values, x + i, y, tones[mark])


def path(rng, at, width):
    """a cord's left edge on every row: out of the mat into its own lane, slow bends inside it, and wider ones
    lower down, where the shorter cords have ended"""
    start, (low, high), length = at
    rows = np.arange(length)
    middle, room = (low + high) / 2, (high - low) / 2 + 0.6
    first, second = rng.uniform(0, 2 * np.pi, 2)
    slow = np.sin(first + rows / rng.uniform(7, 11)) - np.sin(first)
    bends = 0.8 * slow + 0.3 * np.sin(second + rows / rng.uniform(2.4, 3.2))
    into = np.clip(rows / rng.uniform(6, 10), 0, 1)
    into = into * into * (3 - 2 * into)
    freed = 1 + 0.9 * np.clip((rows - 34) / 30, 0, 1)

    line = start + (middle - start) * into + room * bends * into * freed

    return np.round(np.clip(line, 0, width - 3)).astype(int)


def widths(length, thick):
    """thick as it leaves the mat, one pixel for its last quarter"""
    down = np.arange(length) / length

    return np.maximum(1, np.round(thick * (1 - down ** 1.5) + 0.2)).astype(int)


def hair(values, rng, x, y, tones):
    """a thread off a cord's side: out, then down"""
    side, long = int(rng.choice([-1, 1])), int(rng.integers(5, 12))
    for step in range(long):
        dot(values, x, y + step, tones[2])
        if step < 2 or rng.random() < 0.3:
            x += side
            if step == 0:
                dot(values, x, y, tones[2])


def cord(values, rng, at, look):
    length = at[2]
    tones, thick = look
    line, wide = path(rng, at, values.shape[1]), widths(length, thick)
    for step in range(length):
        x, y = int(line[step]), MAT + step
        # where it bends, both columns are held for a row, so it never breaks into corners
        if step and abs(line[step] - line[step - 1]) > 0 and wide[step] == 1:
            dot(values, int(line[step - 1]), y, tones[2])

        bar(values, x, y, int(wide[step]), tones)
        if wide[step] >= 3:
            dot(values, x + int(wide[step]), y, tones[3])
            # the rings of its bark
            if step % 7 == 5:
                dot(values, x, y, tones[1])
                dot(values, x + 1, y, tones[2])

    for share in rng.uniform(0.3, 0.8, 1 if length < 40 else 2 if length < 80 else 3):
        step = int(share * length)
        hair(values, rng, int(line[step]) + int(rng.integers(0, 2)) * int(wide[step]), MAT + step, tones)

    # the tip fades to the shade
    for step in range(max(0, length - 3), length):
        dot(values, int(line[step]), MAT + step, tones[2])


def humped(values, ends, rise, thick, tones):
    """a length of root bowed up over the stone's edge from one knuckle (x, y) to the next"""
    (left, first), (right, last) = ends
    before = None
    for x in range(left, right + 1):
        share = (x - left) / max(1, right - left)
        y = round(first + (last - first) * share - rise * np.sin(np.pi * share))
        for row in range(thick + 1):
            mark = 0 if row == 0 else 1 if row < thick - 1 else 2 if row == thick - 1 else 3
            if mark < 3 or not values[min(y + row, values.shape[0] - 1), x, 3]:
                dot(values, x, y + row, tones[mark])

        # a steep length keeps its body, not a stair of single pixels
        for row in range(min(y, y if before is None else before) + 1, max(y, y if before is None else before)):
            dot(values, x, row, tones[1])

        before = y


def knuckle(values, at, wide, tones):
    """the swelling a cord leaves the mat from"""
    x, y = at
    for row, (inset, across) in enumerate([(1, wide), (0, wide + 2), (0, wide + 2), (0, wide + 1), (1, wide)]):
        bar(values, x - 1 + inset, y - 1 + row, across, tones if row else [tones[0]] * 3)


def finger(values, rng, at, side, tones):
    """from a knuckle up and out into a crack of the stone, thinning into its shade"""
    x, y = at
    for step in range(y + 1):
        left = y - step
        bar(values, x, left, 2 if step < 2 else 1, tones if step < y - 1 else [tones[2]] * 3)
        if rng.random() < 0.8:
            x += side
            # a flat step keeps the finger in one piece
            dot(values, x, left, tones[1 if step < y - 1 else 2])


def mat(values, rng, cords, tones):
    """what holds the cords to the stone: a bow of root between each two of them, fingers up into its cracks,
    no two knuckles on one row"""
    rows = rng.permutation([0, 1, 2, 3])[:len(cords)] + MAT - 2
    knuckles = [(round(start), int(row)) for (start, _, _), row in zip(cords, rows)]
    finger(values, rng, (knuckles[0][0], knuckles[0][1]), -1, tones)
    finger(values, rng, (knuckles[-1][0] + 1, knuckles[-1][1]), 1, tones)
    for i, at in enumerate(knuckles[1:-1]):
        finger(values, rng, at, 1 if i % 2 else -1, tones)

    for (x, y), (right, low) in zip(knuckles, knuckles[1:]):
        humped(values, ((x + 1, y), (right + 1, low)), rng.uniform(-1.2, 1.6), 2, tones)

    for at, (_, _, long) in zip(knuckles, cords):
        knuckle(values, at, 3 if long > 24 else 2, tones)


def cords_of(rng, width, height):
    """[(where it leaves the mat, its lane, how long)]: lanes side by side with clear air between"""
    count = 3 if width < 24 else 4
    if height < 40:
        count -= 1

    room = height - MAT
    share = width / count
    longest = int(rng.integers(1, count)) if count > 2 else int(rng.integers(0, count))
    cords = []
    for i in range(count):
        lane = (round(i * share + 0.5), round((i + 1) * share - 3.5))
        long = room if i == longest else int(room * rng.uniform(0.38, 0.82))
        start = width / 2 + (lane[0] + (lane[1] - lane[0]) / 2 - width / 2) * 0.72
        cords.append((start, lane, max(8, long)))

    return cords


def hanging(name, height, tones, width=22, thick=3):
    rng = dice(f'{name}-grown')
    values = np.zeros((height, width, 4), np.uint8)
    cords = cords_of(rng, width, height)
    # a few threads in the shade behind, in the gaps
    for (_, lane, _), long in zip(cords, rng.uniform(0.2, 0.45, len(cords))):
        x = lane[1] + 2 + int(rng.integers(0, 2))
        for step in range(int((height - MAT) * long)):
            x += int(rng.choice([-1, 0, 0, 0, 0, 1]))
            dot(values, min(x, width - 1), MAT + step, tones[3 if step % 5 else 2])

    for at in sorted(cords, key=lambda one: one[2]):
        cord(values, rng, at, (tones, thick if at[2] > (height - MAT) * 0.6 else 2))

    mat(values, rng, cords, tones)

    return Image.fromarray(values, 'RGBA')


FAMILIES = {
    'hang-root': (GREY, [24, 32, 48, 72, 104], 22),
    'hang-fig': (PALE, [32, 48, 72, 104, 128], 26),
    'fall-fig': (PALE, [24, 32, 48], 18),
}


def build():
    out = {}
    for family, (tones, heights, width) in FAMILIES.items():
        for height in heights:
            longest = not family.startswith('fall') and height == heights[-1]
            out[family if longest else f'{family}-{height}'] = hanging(f'{family}-{height}', height, tones, width)

    return out


if __name__ == '__main__':
    write(build())
