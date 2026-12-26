"""Shapes of leaf masses for the shade that lies on the Four Pools' stones: masks only, no leaf is drawn
with them.
"""
import numpy as np

LEAVES = [np.array(rows) for rows in (
    [[0, 1, 1, 1], [1, 1, 1, 0]],
    [[1, 1, 0], [1, 1, 1], [0, 1, 1]],
    [[0, 1, 1], [1, 1, 1], [1, 1, 0]],
    [[1, 1, 1, 1], [0, 1, 1, 0]],
    [[0, 1], [1, 1], [1, 0]],
)]


def blank(width, height=216):
    return np.zeros((height, width, 4), np.uint8)


def dab(out, x, y, colour, leaf):
    """One leaf, cut at the picture's edges."""
    shape = LEAVES[leaf % len(LEAVES)]
    for down, across in zip(*np.nonzero(shape)):
        row, column = int(y) + down, int(x) + across
        if 0 <= row < out.shape[0] and 0 <= column < out.shape[1]:
            out[row, column] = (*colour, 255)


def filled(out, centre, radii, colour, edge=0.8):
    """A clump's solid body: flat below, round above."""
    rows, columns = np.ogrid[:out.shape[0], :out.shape[1]]
    down = rows - centre[1]
    tall = np.where(down > 0, radii[1] * 0.62, radii[1])
    out[((columns - centre[0]) / radii[0]) ** 2 + (down / tall) ** 2 < edge] = (*colour, 255)


def around(centre, radii, reach, rng):
    """A spot in or on a clump, `reach` from its middle (1 is its edge)."""
    turn = rng.uniform(0, 2 * np.pi)
    tall = radii[1] * (0.62 if np.sin(turn) > 0 else 1)

    return centre[0] + np.cos(turn) * radii[0] * reach, centre[1] + np.sin(turn) * tall * reach


def clump(out, centre, radii, tones, rng):
    """A mass of leaves: `tones` run from its shade to its sunlit tips, each lying higher and more to
    the left than the one under it; with one tone it is flat."""
    filled(out, centre, radii, tones[0])
    for _ in range(int((radii[0] + radii[1]) * 2.4)):
        x, y = around(centre, radii, rng.uniform(0.8, 1.12), rng)
        dab(out, x - 1, y - 1, tones[0], rng.integers(5))

    for step, tone in enumerate(tones[1:], 1):
        share = step / len(tones)
        middle = (centre[0] - radii[0] * share * 0.3, centre[1] - radii[1] * share * 0.52)
        size = (radii[0] * (1 - share * 0.62), radii[1] * (1 - share * 0.72))
        for _ in range(int(size[0] * size[1] * (0.62 - share * 0.4))):
            x, y = around(middle, size, rng.uniform(0, 1) ** 0.55, rng)
            dab(out, x - 1, y - 1, tone, rng.integers(5))
