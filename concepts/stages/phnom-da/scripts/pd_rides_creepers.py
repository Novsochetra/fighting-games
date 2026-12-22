"""The creepers that hang in a gap of the hoist's shaft, where the terraces' brick has come down."""
import numpy as np

from pd_kit_matter import ramp

VINE = ramp('#1f2a1a', '#33452a', '#4c6236', '#6c8444', '#93a65a')


def creepers(picture, open_air, seed):
    """Strands of their own lengths from the gap's head, thick with leaves near it and thinning down."""
    rng = np.random.default_rng(seed)
    heads = open_air.copy()
    heads[1:] &= ~open_air[:-1]
    columns = np.flatnonzero(heads.any(0))
    column = columns[0] + int(rng.integers(4, 10))
    while column < columns[-1] - 3:
        if heads[:, column].any():
            strand(picture, open_air, (column, int(np.argmax(heads[:, column]))), rng)
        column += int(rng.choice((2, 3, 4, 13, 22)))


def strand(picture, open_air, start, rng):
    at, row = float(start[0]), start[1]
    long = int(rng.integers(7, 30))
    for down in range(-3, long):
        at += rng.uniform(-0.4, 0.4)
        x, y = round(at), row + down
        if down >= 0 and not open_air[y, x]:
            return

        picture[y, x] = (*VINE[1], 255)
        leaf = 2 if down < long * 0.4 else 1
        for side in (-1, 1):
            if (down + side) % 3 == 0 and rng.random() < 0.8:
                for step in range(1, leaf + 1):
                    picture[y, x + side * step] = (*VINE[4 - step if side < 0 else 2], 255)
