"""The stone apron before the temple's door: two courses of its own sandstone along the first bund, worn,
one stone lost and grown over, one sunk, a step down to the water, and the last ones lifted by the sugar
palm's roots. The walk line is row `LINE`."""
import numpy as np

from pd_kit_fields import CLAY, GRASS
from pd_kit_matter import noise
from pd_zone_fields_bund import STONE
from pd_zone_fields_tools import blank, picture

LINE, WIDE, TALL = 3, 122, 20
# each stone: from, to, first row under the walk line, how many rows, how pale, how much its right end drops
UPPER = ((0, 17, 0, 5, 0.2, 0), (17, 31, 0, 5, -0.4, 0), (31, 50, 1, 5, 0.3, 0), (62, 80, 0, 5, 0.4, 0), (80, 93, 0, 5, -0.2, 1),
         (93, 111, 0, 5, 0.1, -1), (111, 121, 1, 5, -0.5, 2))
LOWER = ((0, 9, 5, 5, -0.6, 0), (9, 27, 5, 5, -0.3, 0), (27, 41, 6, 4, -0.7, 0), (41, 58, 6, 5, -0.4, 0), (58, 72, 5, 5, -0.6, 0),
         (72, 88, 5, 5, -0.3, 1), (88, 103, 6, 5, -0.8, 0), (103, 116, 6, 5, -0.5, 1))
# the step down to the water stands a little before the wall
STEP = (20, 46, 7, 6, 0.5, 0)
LOST = (50, 62)


def stone(out, spec, seed):
    left, right, first, high, pale, drop = spec
    wide = right - left
    grain = noise((96, 16), (5, 2), seed)
    for i in range(wide):
        top = LINE + first + round(drop * i / wide)
        for deep in range(high):
            tone = 3.1 + pale + grain[deep, i] * 0.9 + (1.4, 0.4, 0, -0.3, -0.9, -1.3)[min(deep, 5)]
            if i in (0, wide - 1) or deep == high - 1:
                tone = 0.7
            elif i == 1:
                tone += 0.6
            # a corner worn round
            if deep == 0 and i in (0, wide - 1):
                continue
            out[top + deep, left + i] = (*STONE[int(np.clip(round(tone), 0, 5))].astype(int), 255)

    return out


def grown_over(out, seed):
    """Clay and grass where the stone is gone, moss in the joints, wet dark at the water's foot."""
    random = np.random.default_rng(seed)
    for column in range(LOST[0] - 1, LOST[1] + 1):
        for row in range(LINE + 1, LINE + 6):
            out[row, column] = (*CLAY[1 + (row < LINE + 3)].astype(int), 255)
        for step in range(-int(random.integers(0, 4)), int(random.integers(2, 6))):
            out[LINE + step, column] = (*GRASS[int(np.clip(4 - max(0, step) * 0.7 + random.integers(-1, 1), 1, 5))].astype(int), 255)
    for left, *_ in UPPER[1:]:
        for row in range(LINE + 1, LINE + 1 + int(random.integers(2, 6))):
            out[row, left + int(random.integers(-1, 2))] = (*GRASS[int(random.integers(1, 4))].astype(int), 255)
    out[LINE + 8:, :, :3] = (out[LINE + 8:, :, :3] * 0.8).astype(np.uint8)

    return out


def apron():
    out = blank(WIDE, TALL)
    for i, spec in enumerate((*LOWER, *UPPER, STEP)):
        out = stone(out, spec, 500 + i)

    return picture(grown_over(out, 77))


def apron_pieces():
    return {'fields-apron': apron()}
