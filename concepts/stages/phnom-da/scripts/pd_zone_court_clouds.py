"""The storm's rags under its high cloud: scraps of the court's own painted sky, lifted out and laid
again somewhere else on a strip that joins at its ends, to drift over the sky they came from."""
import random

import numpy as np
from PIL import Image

from pd_art import BACKDROPS, labelled
from pd_hill_kit import picture_of, rgba

WIDTH, HEIGHT = 504, 216
# only the slate part of the sky, over the gold's upper edge at the screen's left; the dark rags
# higher still, as one before the gold reads as a smudge
DEEPEST, DARKEST_AT = 44, 26
SIZES = (40, 1100)
RAGS = 30
# an end this many rows tall is a cut, not a cloud's own
STRAIGHT = 7


def rags(sky, lighter):
    """Patches of the sky lighter (or darker) than what lies round them, each cut to its own edge."""
    light = sky[..., :3] @ np.array([0.3, 0.59, 0.11])
    broad = np.stack([np.roll(light, (dy, dx), (0, 1)) for dy in (-8, -4, 0, 4, 8) for dx in (-16, -8, 0, 8, 16)]).mean(0)
    slate = sky[..., 2] > sky[..., 0] + 14
    away = light - broad if lighter else broad - light
    labels, count = labelled(slate & (away > 5) & (np.arange(HEIGHT)[:, None] < DEEPEST + 14))
    found = []
    for label in range(1, count + 1):
        rows, columns = np.nonzero(labels == label)
        whole = columns.min() > 1 and columns.max() < WIDTH - 2 and rows.min() > 1
        # a dark one that is all of a piece looks like a fish
        torn = rows.size / (np.ptp(rows) + 1) / (np.ptp(columns) + 1) < 0.36
        if whole and (lighter or torn) and SIZES[0] < rows.size < SIZES[1] and np.ptp(columns) < 150:
            found.append((rows, columns, DEEPEST if lighter else DARKEST_AT))

    return found


def torn_end(rows, columns, seed=7):
    """The pixels a rag keeps: one that ends on the left in a straight cut is torn to a wisp there."""
    end = rows[columns == columns.min()]
    if end.size < STRAIGHT:
        return np.ones(rows.size, bool)

    rng = random.Random(seed)
    middle = end.min() + end.size * 0.35
    cut = {row: abs(row - middle) * 1.7 + rng.choice((0, 0, 1, 3)) for row in range(rows.min(), rows.max() + 1)}

    return columns - columns.min() >= np.array([cut[row] for row in rows])


def clouds():
    sky = rgba(Image.open(BACKDROPS / 'court-sky.png'))
    rng = random.Random(4)
    out = np.zeros((HEIGHT, WIDTH, 4))
    found = rags(sky, True) + rags(sky, False)
    rng.shuffle(found)
    for rows, columns, deepest in found[:RAGS]:
        down = min(rng.randint(-6, 6), deepest - rows.max())
        if rows.min() + down < 0:
            continue
        across = (columns + rng.randint(90, 410)) % WIDTH
        kept = torn_end(rows, columns)
        rows, columns, across = rows[kept], columns[kept], across[kept]
        out[rows + down, across, :3] = sky[rows, columns, :3]
        out[rows + down, across, 3] = 255

    return picture_of(out)
