"""The end wall's stream on the yard's plank cover: it runs along the boards to the one that is gone and goes
down through the gap into the shaft. Columns are offsets in the zone, rows rows of the screen."""
import numpy as np

from pd_hill_kit import picture_of

FOAM, PALE, SILT = (228, 230, 218), (190, 186, 168), (134, 112, 88)
FRAMES = 4
# the film: from under the stream's foam to the gap's edge, on the boards' first row
LEFT, RIGHT = 1096, 1122
EDGE = 1104
# the strand that falls through: how much of each of its columns is water, in a picture that runs on
STRAND, LONG = (0.35, 0.8, 0.95, 0.6, 0.3), 32


def film(frame):
    """`cut-cover-run`: the water on the boards, its bright runs on their way to the gap, and its bend over
    the edge."""
    pixels = np.zeros((6, RIGHT - LEFT, 4))
    for x in range(EDGE - 1, RIGHT):
        beat = (x + frame * 3) % 12
        pixels[1, x - LEFT] = (*(FOAM if beat < 4 else PALE if beat < 7 else SILT), 235)
        if (x * 5 + frame * 3) % 11 < 5:
            pixels[2, x - LEFT] = (*SILT, 190)
    for i, x in enumerate(range(EDGE - 2, EDGE - 7, -1)):
        pixels[1 + (i > 0) + (i > 2), x - LEFT] = (*(FOAM if (i + frame) % 3 else PALE), 240)

    return picture_of(pixels)


def strand():
    """`cut-seep`: broken threads of silty water; its foot runs on into its top."""
    rng = np.random.default_rng(27)
    pixels = np.zeros((LONG, len(STRAND), 4))
    for column, share in enumerate(STRAND):
        row = int(rng.integers(0, LONG))
        for _ in range(3):
            long = round(LONG / 3 * share * rng.uniform(0.8, 1.2))
            tone = FOAM if column in (1, 2) else PALE
            for down in range(long):
                pixels[(row + down) % LONG, column] = (*(tone if down < long * 0.7 else PALE), 235)
            row += LONG // 3

    return picture_of(pixels)


def seep():
    return {**{f'cut-cover-run-{frame}': film(frame) for frame in range(FRAMES)}, 'cut-seep': strand()}
