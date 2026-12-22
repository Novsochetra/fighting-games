"""Water that pours in a backdrop: the frames of a layer's `flow`, side by side in one sheet. The
light runs down each strand by a whole number of rows a frame, so the last frame meets the first."""
import random

import numpy as np

from pd_hill_kit import picture_of

SILTY = ((206, 214, 208), (174, 182, 172), (142, 146, 130), (112, 112, 94))
FRAMES = 8
LOOP = 24


def strand_paint(rng):
    """How light each row of a strand's column is, over one loop."""
    paint = np.full(LOOP, 1)
    for _ in range(3):
        start, long = rng.randrange(LOOP), rng.randint(3, 7)
        paint[[(start + i) % LOOP for i in range(long)]] = 0
    for _ in range(2):
        start, long = rng.randrange(LOOP), rng.randint(2, 5)
        paint[[(start + i) % LOOP for i in range(long)]] = 2

    return paint


def spill(size, strands, lean, foot, seed=3, colours=SILTY):
    """`strands` are (left at the foot, width, top row); each leaves the lip `lean` px to the right
    and curves down to its place over the first rows. `foot` is the row it breaks on."""
    width, height = size
    rng = random.Random(seed)
    sheet = np.zeros((height, width * FRAMES, 4))
    for left, wide, top in strands:
        for i in range(wide):
            paint = strand_paint(rng)
            edge = i in (0, wide - 1) and wide > 2
            for frame in range(FRAMES):
                for y in range(top, foot):
                    fall = y - top
                    x = left + i + round(lean * max(0, 1 - fall / 9) ** 1.6)
                    tone = paint[(fall - frame * LOOP // FRAMES) % LOOP] + edge
                    torn = edge and fall > 14 and (fall * 5 + i * 7 - frame * 3) % 11 < 3
                    if not torn and 0 <= x < width:
                        sheet[y, frame * width + x] = (*colours[min(tone, 3)], 255)
    splash(sheet, width, strands, foot, colours)

    return picture_of(sheet)


def splash(sheet, width, strands, foot, colours):
    """Drops thrown up where the strands break, in two beats a loop."""
    for frame in range(FRAMES):
        rng = random.Random(frame % 4 + 40)
        rise = (2, 4, 5, 3)[frame % 4]
        for left, wide, _ in strands:
            for _ in range(wide + 3):
                x = left + rng.randint(-4, wide + 3)
                y = foot - 1 - rng.randint(0, rise)
                if 0 <= x < width and 0 <= y < sheet.shape[0]:
                    sheet[y, frame * width + x] = (*colours[rng.choice((0, 0, 1))], 255)
