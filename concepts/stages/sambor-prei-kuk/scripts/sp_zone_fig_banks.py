"""Where the Fig Ruin's seep ends: the fallen brick it runs in behind (`fx/fi-bank-a.png`, `-b.png`), laid over
the water's two cut ends. Row WATER is the water's top: the heap in front is dry, wet along its edge with
foam in its corners, and what lies under the water takes its colour, more the deeper it lies.

    python3 sp_zone_fig_banks.py [--look]
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice, save
from sp_zone_fig_draw import BARK, CLAY, LATERITE, blank, brick, dot, looked, only_looking, root, tuft

SIZE = (46, 32)
WATER = 10
BODY = np.array((74, 124, 114), float)
DEEP = np.array((38, 74, 80), float)
FOAM = [(226, 216, 178), (150, 192, 170)]
# what lies under the water, then the heap in front of its end, dry to the foot of the screen: (left, top,
# width, height) from the back to the front, no two courses ending on one line
SUNK = [(20, 25, 21, 6), (16, 18, 15, 6), (33, 20, 6, 4), (14, 12, 13, 5), (29, 15, 6, 4)]
DRY = [(1, 26, 16, 6), (0, 19, 7, 6), (8, 20, 10, 5), (2, 12, 12, 6), (0, 5, 8, 6), (9, 7, 9, 4), (15, 13, 5, 4)]
SUNK_B = [(5, 26, 20, 5), (14, 19, 14, 6), (7, 21, 6, 4), (17, 13, 13, 5), (10, 15, 5, 3)]
DRY_B = [(27, 25, 17, 6), (31, 18, 13, 6), (24, 19, 6, 5), (29, 11, 9, 6), (38, 12, 7, 5), (33, 4, 11, 6), (26, 8, 6, 4)]


def sunk(values, rng):
    """the water's colour, stronger the deeper it lies, and a slow glint here and there"""
    for y in range(WATER, values.shape[0]):
        share = min(0.86, 0.5 + 0.022 * (y - WATER))
        water = BODY + (DEEP - BODY) * min(1, (y - WATER) / 26)
        solid = values[y, :, 3] > 0
        values[y, solid, :3] = values[y, solid, :3] * (1 - share) + water * share

    for _ in range(4):
        x, y = int(rng.integers(4, values.shape[1] - 8)), int(rng.integers(WATER + 4, values.shape[0] - 6))
        for i in range(int(rng.integers(2, 5))):
            if values[y, x + i, 3]:
                dot(values, x + i, y, (112, 158, 142))


def wetted(values, side, rng):
    """the dry heap along its edge to the water: dark where it is wet, foam where the water's top meets it"""
    for y in range(3, values.shape[0]):
        solid = np.nonzero(values[y, :, 3])[0]
        if not len(solid):
            continue

        edge = solid.max() if side > 0 else solid.min()
        for i in range(int(rng.integers(2, 5))):
            x = edge - side * i
            values[y, x, :3] = values[y, x, :3] * 0.62 + DEEP * 0.12

        if y >= WATER and rng.random() < 0.55:
            dot(values, edge + side, y, FOAM[1])

        if y in (WATER, WATER + 1):
            for i in range(1, 4 if y == WATER else 2):
                dot(values, edge + side * i, y, FOAM[0])


def heap(name, stones, rng, tones=CLAY):
    values = blank(*SIZE)
    for stone in stones:
        brick(values, stone, rng, tones if rng.random() < 0.7 else LATERITE, chipped=0.8)

    return values


def bank(name, stones, look):
    side, points, tufts = look
    rng = dice(name)
    under, front = heap(name, stones[0], rng), heap(name, stones[1], rng)
    sunk(under, rng)
    wetted(front, side, rng)
    for x, y in tufts:
        tuft(front, x, y, rng)

    root(front, points, rng, BARK)
    under[front[..., 3] > 0] = front[front[..., 3] > 0]

    return Image.fromarray(under, 'RGBA')


def build():
    left = (1, [(0, 1, 1.8), (5, 5, 1.6), (4, 12, 1.4), (8, 18, 1.2), (6, 25, 1), (8, 31, 0.7)], [(13, 6), (3, 4)])
    right = (-1, [(45, 2, 1.8), (38, 4, 1.7), (35, 10, 1.4), (36, 17, 1.2), (31, 23, 1), (32, 30, 0.7)], [(41, 3), (28, 7)])

    return {'fi-bank-a': bank('fi-bank-a', (SUNK, DRY), left), 'fi-bank-b': bank('fi-bank-b', (SUNK_B, DRY_B), right)}


def main():
    made = build()
    looked(made, 10, (74, 124, 114, 255))
    if not only_looking():
        for name, image in made.items():
            save(image, name, 'fx')

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
