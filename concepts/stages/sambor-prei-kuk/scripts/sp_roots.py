"""Roots and creepers grown a pixel at a time: lit on their left, shaded on their right, each from the dice of
its own name, so a picture comes out the same every time.
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice

ROOT = [(214, 196, 156), (158, 134, 102), (92, 78, 66)]
FIG_ROOT = [(196, 200, 176), (140, 146, 124), (78, 90, 84)]
RUST_ROOT = [(172, 112, 78), (122, 72, 54), (70, 48, 46)]
LEAF = [(168, 166, 84), (118, 124, 62), (62, 78, 58)]
DRY = [(206, 168, 92), (156, 116, 62), (92, 72, 54)]


def dot(values, x, y, colour):
    if 0 <= x < values.shape[1] and 0 <= y < values.shape[0]:
        values[y, x] = (*colour, 255)


def strand(values, rng, x, y, length, thick, tones, wander=0.45, fork=0.05, bias=0.0):
    # one root let down from (x, y): lit on its left, shaded on its right, thinner as it goes; `bias`
    # leans it to one side
    for step in range(length):
        wide = max(1, round(thick * (1 - 0.8 * step / length)))
        for i in range(wide):
            tone = tones[0] if i < max(1, wide // 3) and wide > 1 else tones[2] if i == wide - 1 and wide > 1 else tones[1]
            dot(values, round(x) + i, y + step, tone)

        if rng.random() < wander:
            x = min(max(0, x + bias + rng.uniform(-0.9, 0.9)), values.shape[1] - 1)

        if thick > 1 and length * 0.15 < step < length * 0.85 and rng.random() < fork:
            side = int(rng.choice([-1, 1]))
            strand(values, rng, x + side, y + step, int((length - step) * rng.uniform(0.5, 0.95)), max(1, thick - 1), tones, 0.8, 0.02, side * 0.35)


LEAVES = [
    ['.ab.', 'abbc', '.bc.'],
    ['ab..', 'abbc', '..cc'],
    ['..ab', 'abbc', 'cc..'],
    ['.a.', 'abc', '.b.', '.c.'],
]


def leaf(values, x, y, shape, tones):
    for row, line in enumerate(shape):
        for column, mark in enumerate(line):
            if mark != '.':
                dot(values, x + column, y + row, tones['abc'.index(mark)])


def creeper(values, rng, x, length, tones, stem, every=3):
    side = 1
    for step in range(length):
        dot(values, round(x), step, stem)
        if rng.random() < 0.3:
            x = min(max(3, x + int(rng.integers(-1, 2))), values.shape[1] - 5)

        if step % every == 1 and step < length - 2:
            shape = LEAVES[int(rng.integers(len(LEAVES)))]
            leaf(values, round(x) + (1 if side > 0 else -len(shape[0])), step - 1, shape, tones)
            side = -side

    leaf(values, round(x) - 1, length - 4, LEAVES[3], tones)


def creepers(name, length, tones, width=22, strands=4, stem=(96, 82, 58)):
    # a shaded curtain first, the lit strands over it, longest near the middle
    rng = dice(name)
    values = np.zeros((length, width, 4), np.uint8)
    shade = [tones[2], tones[2], tuple(c * 3 // 4 for c in tones[2])]
    for front in (False, True):
        for i in range(strands):
            at = (i + (0.5 if front else 0.2)) / strands
            far = 1 - 0.75 * abs(at - 0.55) * rng.uniform(0.8, 1.4)
            long = length if front and i == strands // 2 else int(length * far * rng.uniform(0.55, 0.92))
            creeper(values, rng, int(width * at), max(6, long), tones if front else shade, stem, 3 if front else 2)

    return Image.fromarray(values, 'RGBA')


def fringe(name, length):
    # a skirt of roots with leafy strands through it, longest a little off its middle
    rng = dice(name)
    values = np.zeros((length, 44, 4), np.uint8)
    for x in range(1, 43, 2):
        far = 1 - abs(x - 19) / 30
        strand(values, rng, x, 0, max(4, int(length * far * rng.uniform(0.3, 0.8))), 1, [(70, 64, 56)] * 3, 0.35, 0)

    for x in range(2, 42, 6):
        far = 1 - abs(x - 19) / 34
        strand(values, rng, x, 0, max(5, int(length * far * rng.uniform(0.5, 1.0))), 2, ROOT, 0.4, 0.03)

    for x in (7, 17, 24, 35):
        creeper(values, rng, x, int(length * rng.uniform(0.45, 1.0) * (1 - abs(x - 20) / 50)), LEAF, (96, 82, 58))

    return Image.fromarray(values, 'RGBA')
