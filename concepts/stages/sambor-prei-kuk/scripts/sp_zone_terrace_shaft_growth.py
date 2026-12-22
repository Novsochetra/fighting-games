"""What has grown over the wall the last hoist rises along (sp_zone_terrace_shaft.py), and what was laid over it: the
fig's roots, moss on its ledges, ferns in its holes, and the old temple's plaster with its painted band.
"""
import numpy as np

from sp_zone_fig_draw import blank, root
from sp_zone_terrace_shaft_bond import ROWS, WIDTH
from sp_zone_terrace_stone import FROND
# a fig's bark in the day at the top, and in the deep of the shaft
BARK_LIT = [(226, 218, 186), (186, 180, 150), (142, 146, 122), (94, 112, 108), (50, 72, 80)]
BARK_DEEP = [(172, 176, 154), (128, 138, 122), (92, 106, 98), (58, 80, 82), (30, 50, 60)]


def deeper(row):
    share = min(1.0, max(0.0, (row - 60) / 420))

    return [tuple(round(a + (b - a) * share) for a, b in zip(lit, deep)) for lit, deep in zip(BARK_LIT, BARK_DEEP)]


def rooted(shaft, runs, seed=5):
    """each of `runs` a root's path as (x, y, radius), over the wall and throwing its shade on it to the lower right; where
    they lie"""
    rng = np.random.default_rng(seed)
    grown = np.zeros((ROWS, WIDTH), bool)
    for points in runs:
        layer = blank(WIDTH, ROWS)
        root(layer, points, rng, deeper(sum(y for _, y, _ in points) / len(points)))
        solid = layer[..., 3] > 0
        thick = max(radius for *_, radius in points)
        for reach, by in ((1, 2.6), (2, 2.2), (3, 1.7), (5, 1.3)):
            if reach > thick * 0.7 + 1:
                continue

            cast = np.zeros_like(solid)
            cast[reach:, reach:] = solid[:-reach, :-reach]
            shaft.step[cast & ~solid] -= by if reach == 1 else 0.9

        for y, x in zip(*np.nonzero(solid)):
            shaft.paint(int(x), int(y), layer[y, x, :3])

        grown |= solid

    return grown


def sprig(shaft, x, y):
    """a fern hanging out of a hole in the wall, its leaflets in pairs down each frond"""
    for reach, lean in ((13, -1.5), (17, 0.5), (12, 1.9)):
        for i in range(reach):
            column, row = round(x + lean * np.sqrt(i) * 1.1), y - 1 + round(i * 0.9)
            shaft.paint(column, row, FROND[0 if i < reach * 0.3 else 1])
            wide = 2 if i < reach * 0.6 else 1
            for step in range(1, wide + 1) if i % 2 else ():
                shaft.paint(column - step, row + step - 1, FROND[1])
                shaft.paint(column + step, row + step - 1, FROND[2])


def cushion(shaft, x, y, wide):
    """moss sitting on a ledge, lumpy on top, strands of it hanging over"""
    rng = shaft.rng
    for column in range(wide):
        light = shaft.light(min(WIDTH - 1, x + column), y) * 9
        edge = min(column, wide - 1 - column)
        high = 1 + (edge > 1 and rng.random() < 0.6) + (edge > 3)
        for row in range(-high, 1 + int(rng.integers(0, 4)) * (edge > 0)):
            step = light + (1.8 if row == -high else 0.6 if row < 1 else -0.9)
            shaft.put(x + column, y + row, step, 'moss')


def plastered(shaft, blobs, seed=8):
    """scraps of plaster still on the brick: `blobs` (x, y, across, down). Their edge is broken, thick enough to be lit on
    the left and throw a shade on the right, and along each runs what is left of a painted band of leaves"""
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:ROWS, 0:WIDTH]
    ragged = sum(np.sin(xs / a + b) * np.sin(ys / c + d) for a, b, c, d in rng.uniform((2, 0, 2, 0), (7, 6, 6, 6), (5, 4)))
    kept = np.zeros((ROWS, WIDTH), bool)
    for x, y, across, down in blobs:
        kept |= np.hypot((xs - x) / across, (ys - y) / down) + ragged * 0.13 < 1

    # rain has run down it, and where it is loosest it has lost its skin
    streaks = np.repeat(rng.normal(0, 0.55, WIDTH // 3 + 1), 3)[:WIDTH]
    worn = ragged > 1.7
    for y, x in zip(*np.nonzero(kept)):
        left, up = not kept[y, x - 1], not kept[y - 1, x]
        right, down = not kept[y, min(WIDTH - 1, x + 1)], not kept[min(ROWS - 1, y + 1), x]
        step = shaft.light(x, y) * 9 + 0.8 + streaks[x] - 1.3 * worn[y, x]
        step += 1.4 * (left or up) - 1.8 * (right or down) - 1.1 * (rng.random() < 0.04)
        shaft.put(x, y, step, 'plaster')

    for reach in (1, 2):
        cast = np.zeros_like(kept)
        cast[reach:, reach:] = kept[:-reach, :-reach]
        shaft.step[cast & ~kept] -= 1.5

    return kept


LEAF = ['...1...', '..121..', '.12321.', '.12321.', '..131..', '1..1..1', '.11111.']


def painted_band(shaft, kept, row, seed=9):
    """leaves standing side by side between two lines, ochre gone pale, and gone altogether here and there"""
    rng = np.random.default_rng(seed)
    gone = np.repeat(rng.random(WIDTH // 5 + 1), 5)[:WIDTH] < 0.16
    for x in range(WIDTH):
        for y, mark in [(row - 3, '1'), (row + len(LEAF) + 2, '1')] + [(row + i, line[x % 7]) for i, line in enumerate(LEAF)]:
            if mark != '.' and kept[y, x] and kept[y, x - 1] and not gone[x] and rng.random() > 0.08:
                shaft.put(x, y, shaft.light(x, y) * 9 - {'1': 1.4, '2': 0.4, '3': 2.2}[mark], 'ochre')
