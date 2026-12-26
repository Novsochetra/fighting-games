"""The rope the raiders' buffalo draws their raft by, two sheet px to a world px, a picture for each of
his four strokes: the painter's twisted rope of the cradle (`ride/np-rope`), bent in a slight bow from
the lashing on the raft's bow to the loop round his neck, with a painted knot of the raft's own net
where it is tied. Every cell is held at his middle on the row the lake stands at, as he is."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS
from np_gallop_horse import LAKE, row

CELL, MIDDLE, WATER = (140, 56), 112, 40
# from his middle, over the water: the lashing on the raft (`lead` 44 and its deck 12 over the water)
RAFT = (-105, -18)
# down round his neck behind the horns and the ear: row over the water, and how far before his middle
NECK = {-21: 4, -18: 5, -14: 8, -10: 11, -6: 15, -2: 20, 0: 22}
KNOT_ROW = -12
# how much lower his shoulders lie in each stroke (`RISES` in render/scene/gallop/buffalo.js), and how
# deep the rope hangs in it: least as he pulls
SINKS, HANGS = (2, 0, 2, 4), (7, 6, 8, 9)
KNOT, KNOT_AT = (121, 69, 127, 75), (3, 3)
# the raft's own rope is a little browner than the cradle's
BROWNER = np.array([0.95, 0.88, 0.9, 1])
# the loop goes out of the light on its way under him
SHADED = 0.7


def twisted():
    """The rope's rows: a dark edge, three strands wide, a dark edge."""
    rope = np.asarray(Image.open(BACKDROPS / 'ride' / 'np-rope.png').convert('RGBA'))

    return rope * BROWNER


def bent(cell, rope, path, darkest=1):
    """The rope laid along a path of close points: each pixel takes the strand it is off the path by,
    and the row of the twist it is along it by."""
    steps = np.diff(path, axis=0, prepend=path[:1])
    lengths = np.cumsum(np.hypot(*steps.T))
    steps[0] = steps[1]
    for y, x in np.ndindex(cell.shape[:2]):
        off = np.array([x, y]) - path
        near = np.hypot(*off.T).argmin()
        if not 0 < near < len(path) - 1:
            continue

        ahead = steps[near] / np.hypot(*steps[near])
        strand = round(ahead[0] * off[near][1] - ahead[1] * off[near][0]) + 2
        if 0 <= strand < rope.shape[1]:
            light = 1 - (1 - darkest) * near / len(path)
            cell[y, x] = (rope[int(lengths[near]) % len(rope), strand] * (light, light, light, 1)).round()


def loop(cell, rope, sink):
    rows = np.linspace(min(NECK), max(NECK), 200)
    along = np.interp(rows, list(NECK), list(NECK.values()))
    bent(cell, rope, np.stack([MIDDLE + along, WATER + sink + rows], 1), SHADED)


def bow(cell, rope, sink, hang):
    knot = (int(np.interp(KNOT_ROW, list(NECK), list(NECK.values()))), KNOT_ROW + sink)
    share = np.linspace(0, 1, 400)
    along = RAFT[0] + (knot[0] - RAFT[0]) * share
    rows = RAFT[1] + (knot[1] - RAFT[1]) * share + 4 * hang * share * (1 - share)
    bent(cell, rope, np.stack([MIDDLE + along, WATER + rows], 1))

    return knot


def tied(cell, knot):
    raft = np.asarray(Image.open(LAKE.parent / 'boats' / 'np-buffalo-raft.png').convert('RGBA'))
    left, top, right, foot = KNOT
    painted = raft[top:foot, left:right]
    y, x = WATER + knot[1] - KNOT_AT[1], MIDDLE + knot[0] - KNOT_AT[0]
    cell[y : y + painted.shape[0], x : x + painted.shape[1]] = painted


def main():
    rope, cells = twisted(), []
    for sink, hang in zip(SINKS, HANGS):
        cell = np.zeros((CELL[1], CELL[0], 4), np.uint8)
        loop(cell, rope, sink)
        tied(cell, bow(cell, rope, sink, hang))
        cells.append(Image.fromarray(cell))

    row(cells).save(LAKE / 'np-tow.png', optimize=True)


if __name__ == '__main__':
    main()
