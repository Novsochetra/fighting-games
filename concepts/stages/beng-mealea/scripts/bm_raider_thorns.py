"""The long thorns of the Thorn Bearer's hurdle: bent, thick at the root, one pixel at the tip, drawn at the
angle they point in, so none is a turned drawing."""
import numpy as np

from bm_raider_inks import CLEAR

LINE = 0
BESIDE = ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))


def bent_line(first, last, long):
    """The pixels of a line that sets out at one angle and ends at another, no corner doubled."""
    steps = np.arange(0, long, 0.1)
    turn = np.radians(first + (last - first) * steps / long)
    spots = np.stack([np.cumsum(np.cos(turn)), np.cumsum(np.sin(turn))], 1) * 0.1
    path = []
    for spot in map(tuple, np.floor(spots + 0.5).astype(int).tolist()):
        if spot in path:
            continue

        while len(path) > 1 and max(abs(spot[0] - path[-2][0]), abs(spot[1] - path[-2][1])) == 1:
            path.pop()

        path.append(spot)

    return path


def thorn(first, last, long):
    """`(x, y, ink)` of each pixel from its root: its lit edge first, its thickness under it or at
    its right, where the light does not come."""
    path = bent_line(first, last, long)
    level = abs(np.cos(np.radians((first + last) / 2))) > 0.7
    along, down = (0, -1) if level else (1, 0)
    spots = {}
    for place, (x, y) in enumerate(path):
        thick = 3 if place < long * 0.25 else 2 if place < long * 0.65 else 1
        for layer in range(thick):
            ink = 'cream_shade' if place < 1 or layer == 2 else 'skin_light' if layer else 'cream'
            spots.setdefault((x + along * layer, y + down * layer), ink)

    return [(x, y, ink) for (x, y), ink in spots.items()]


def stamped(grid, inks, root, shape):
    """A thorn on the grid, `root` its column and row there, a dark line round it where it crosses the canes."""
    column, row = root
    spots = [(row - y, column + x, ink) for x, y, ink in shape]
    under = grid.copy()
    for down, along, _ in spots:
        for up, side in BESIDE:
            if under[down + up, along + side] != CLEAR:
                grid[down + up, along + side] = LINE

    for down, along, ink in spots:
        grid[down, along] = inks.at[ink]
