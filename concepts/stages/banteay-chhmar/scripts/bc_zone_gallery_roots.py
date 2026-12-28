"""Fig roots that have grown over the Carved Gallery's fallen stones (`zg-roots*`): a few strong ones
that part and part again on their way down, lit on their left, in the wall's own light.
"""
import math

from bc_ec_common import stillness
from bc_ec_lib import RAMPS, Brush

RAMPS['olive'] = [(24, 40, 44), (40, 64, 60), (72, 92, 66), (92, 108, 72), (118, 130, 82), (152, 158, 98)]
RAMPS['fig'] = [(30, 44, 48), (66, 82, 78), (104, 116, 98), (142, 146, 118), (172, 170, 138), (206, 200, 164)]
# each root: its points from the top down, its thickness there and at its end
STRONG = (
    (((20, 0), (17, 16), (22, 34), (15, 54), (11, 74), (4, 90)), 7, 3),
    (((21, 30), (28, 46), (26, 64), (32, 84)), 5, 1),
    (((16, 12), (8, 24), (9, 40), (3, 58)), 4, 1),
    (((26, 62), (21, 76), (22, 90)), 3, 1),
    (((23, 4), (33, 14), (35, 30), (40, 48)), 4, 1),
)
SLIM = (
    (((13, 0), (11, 14), (15, 30), (10, 48), (12, 66)), 5, 1),
    (((14, 28), (20, 42), (19, 58)), 3, 1),
    (((12, 8), (5, 20), (6, 36)), 3, 1),
)


def along(points, steps=26):
    """Spots on a line that bends softly through the points, with how far each is from its start."""
    whole = len(points) - 1
    for i in range(whole):
        (ax, ay), (bx, by) = points[i], points[i + 1]
        for step in range(steps):
            share = step / steps
            soft = (1 - math.cos(math.pi * share)) / 2
            yield ax + (bx - ax) * soft, ay + (by - ay) * share, (i + share) / whole


def root(brush, points, thick, thin):
    spots = [(round(x), round(y), thick + (thin - thick) * far) for x, y, far in along(points)]
    for x, y, wide in spots:
        half = wide / 2
        brush.rect(round(x - half) - 1, y, round(x + half), y, 0)

    for x, y, wide in spots:
        left, right = round(x - wide / 2), round(x + wide / 2) - 1
        brush.rect(left, y, right, y, 3)
        brush.dot(left, y, 4)
        if wide > 3:
            brush.dot(left + 1, y, 5 if y % 7 < 4 else 4)
            brush.dot(right - 1, y, 2 if (y * 3 + x) % 5 else 1)

        brush.dot(right, y, 1 if wide > 2 else 2)


def grown(width, height, roots, seed):
    brush = Brush(width, height, 'fig', seed)
    for points, thick, thin in reversed(roots):
        root(brush, points, thick, thin)

    moss = Brush(width, height, 'olive', seed)
    solid = brush.image.getchannel('A').load()
    for x in range(width):
        for y in range(moss.dice.randint(1, 4)):
            if solid[x, y] or (x + y) % 3:
                moss.dot(x, y, 3 + (y == 0) - (y > 2))

    brush.image.alpha_composite(moss.image.crop((0, 0, width, 5)))

    return brush.image


def root_pieces():
    return {
        'zg-roots': stillness(grown(43, 92, STRONG, 4)),
        'zg-roots-slim': stillness(grown(24, 68, SLIM, 9)),
    }
