"""Water that brims over a rimstone lip into the next basin: strands of it with the stone showing
between them, bending out over the lip, running down, and white where they land. Eight frames."""
import numpy as np
from PIL import Image

from pb_art import save
from pb_layers_day_kit import rgb

FRAMES = 8
WIDE = 26
INKS = [rgb(ink) for ink in ('#4f9f9c', '#7fcabf', '#b4e8da', '#f2fdf0')]
FOAM = [rgb(ink) for ink in ('#a9e0d4', '#e2f8ec', '#ffffff')]
# the lip is this far in from the picture's left edge: over it the water still lies level
LIP = 7
# (first column past the lip, width, rows it hangs back) of each strand
STRANDS = [(0, 3, 0), (4, 4, 1), (9, 2, 0), (12, 3, 2)]
BEAT = 16


def strand(out, spec, tall, frame):
    first, wide, late = spec
    for row in range(tall):
        # it leaves the lip in a curve: the first rows still travel outward
        out_by = min(2, row // 2)
        for i in range(wide):
            run = (row - frame * 2 + first * 5 + i * 3 + late * 4) % BEAT
            level = 3 if run < 3 else 2 if run < 7 else 1
            if i == wide - 1:
                level = min(level, 1) if run > 2 else 2

            put(out, LIP + first + i + out_by - 2, row, INKS[level])

    put(out, LIP + first + wide - 1, tall - 2, INKS[0])


def put(out, x, y, ink):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*np.asarray(ink).round().astype(np.uint8), 255)


def over_the_lip(out, frame):
    for i in range(LIP + 1):
        put(out, i, 0, INKS[3] if (i + frame) % 5 < 2 else INKS[2])
        if i > 2:
            put(out, i, 1, INKS[1] if (i - frame) % 4 else INKS[2])


def landing(out, tall, frame):
    """White water where it lands, thrown up in turns, and a ring that goes out."""
    chance = np.random.default_rng(frame * 7 + tall)
    for i in range(4, 24):
        high = 1 + int(chance.integers(0, 3)) if 6 <= i <= 21 else int(chance.integers(0, 2))
        for up in range(high):
            put(out, i, tall - up, FOAM[2 if up == high - 1 else 1])

        if i % 3 == frame % 3:
            put(out, i, tall + 1, FOAM[0])

    for i in (int(chance.integers(3, 12)), int(chance.integers(14, 25))):
        put(out, i, tall - 4 - int(chance.integers(0, 3)), FOAM[2])

    ring = frame % 4
    for i in range(3):
        put(out, 3 - ring + i, tall + 1, FOAM[0])
        put(out, 21 + ring + i, tall + 1, FOAM[0])


def pour(tall, frame):
    out = np.zeros((tall + 3, WIDE, 4), np.uint8)
    for spec in STRANDS:
        strand(out, spec, tall, frame)

    over_the_lip(out, frame)
    landing(out, tall, frame)

    return Image.fromarray(out, 'RGBA')


if __name__ == '__main__':
    for tall in (16, 32):
        for frame in range(FRAMES):
            save(pour(tall, frame), f'fx/zs-pour-{tall}-{frame}.png')
