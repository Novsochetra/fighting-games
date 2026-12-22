"""What the years put on the Ravine's broken tower: the thorn tree rooted in its crown, dry grass on every
ledge, and at its foot the drift of brick that was its corner, half gone under straw."""
import numpy as np

BARK = np.array([(42, 54, 60), (78, 72, 66), (116, 100, 82), (156, 136, 106), (194, 174, 136)], float)
LEAVES = np.array([(56, 70, 60), (84, 90, 58), (120, 118, 66), (160, 150, 82), (198, 182, 108)], float)
STRAW = np.array([(120, 84, 48), (168, 128, 70), (208, 172, 100), (236, 208, 140)], float)
CLAY = np.array([(46, 60, 68), (98, 66, 58), (140, 84, 60), (178, 108, 70), (208, 138, 90), (236, 184, 128)], float)

# each limb from its root out: (x, y, how thick)
LIMBS = [
    [(182, 27, 5), (180, 21, 4), (176, 16, 4), (171, 13, 3), (163, 10, 2), (155, 9, 1), (149, 6, 1)],
    [(180, 21, 4), (184, 15, 3), (190, 11, 3), (197, 9, 2), (205, 8, 1), (211, 5, 1)],
    [(177, 16, 3), (178, 11, 2), (175, 6, 2), (171, 3, 1)], [(184, 15, 2), (185, 9, 2), (189, 5, 1), (192, 3, 1)],
    [(163, 10, 1), (158, 13, 1), (153, 14, 1)], [(171, 13, 1), (166, 6, 1), (161, 4, 1)], [(197, 9, 1), (202, 12, 1), (208, 12, 1)],
    [(190, 11, 1), (197, 5, 1), (201, 3, 1)], [(155, 9, 1), (147, 11, 1)],
]
ROOTS = [
    [(182, 26, 3), (178, 31, 2), (176, 38, 2), (178, 47, 1), (176, 56, 1)], [(184, 26, 3), (188, 32, 2), (189, 41, 2), (187, 50, 1), (189, 62, 1)],
    [(183, 27, 2), (183, 36, 1), (182, 44, 1)],
]
# flat tufts at the ends of its twigs: (middle, row, half as wide)
CLUMPS = [
    (150, 5, 8), (161, 4, 8), (172, 2, 9), (184, 4, 7), (194, 2, 9), (205, 3, 8), (213, 5, 5), (147, 11, 5), (154, 14, 5),
    (209, 12, 5), (166, 9, 5), (200, 8, 5),
]
# straw on its ledges: (left, right, row, how tall)
LEDGES = [(119, 143, 144, 5), (190, 209, 144, 4), (185, 207, 66, 5), (190, 201, 34, 4), (134, 144, 109, 4), (125, 132, 88, 4), (147, 152, 53, 3)]


def dot(values, x, y, tone, tones):
    if 0 <= y < values.shape[0] and 0 <= x < values.shape[1]:
        values[y, x] = (*tones[int(np.clip(round(tone), 0, len(tones) - 1))], 255)


def limb(values, line, tones=BARK, lit=0.0):
    """round, pale on the side toward the sun, its grain broken"""
    for (x0, y0, thick0), (x1, y1, thick1) in zip(line, line[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps + 1):
            share = i / steps
            x, y, thick = (a + (b - a) * share for a, b in ((x0, x1), (y0, y1), (thick0, thick1)))
            wide = max(1, round(thick))
            for j in range(wide):
                tone = 3.4 - 2.6 * (j + 0.5) / wide + lit + (0.8 if (i * 5 + j) % 7 == 0 else 0)
                at = (round(x) - wide // 2 + j, round(y)) if abs(y1 - y0) >= abs(x1 - x0) else (round(x), round(y) - wide // 2 + j)
                dot(values, *at, tone, tones)


def clump(values, spot, chance):
    """a flat cushion of small leaves, open underneath, pale along its top"""
    middle, row, half = spot
    for x in range(middle - half, middle + half + 1):
        across = abs(x - middle) / (half + 0.5)
        tall = 3.2 * (1 - across ** 2) ** 0.5 + chance.uniform(-0.8, 0.8)
        for up in range(round(tall) + 1):
            if up == 0 and chance.random() < 0.45:
                continue

            side = -0.9 if x > middle + half * 0.3 else 0
            dot(values, x, row - up + 1, 0.6 + 3.4 * up / max(1, tall) + side + chance.uniform(-0.6, 0.5), LEAVES)

        if chance.random() < 0.2:
            dot(values, x, row + 2 + int(chance.integers(0, 2)), 0.6, LEAVES)


def thorn_tree(values):
    chance = np.random.default_rng(17)
    for line in ROOTS:
        limb(values, line, lit=-0.6)

    for spot in CLUMPS[::2]:
        clump(values, spot, chance)

    for line in LIMBS[::-1]:
        limb(values, line)

    for spot in CLUMPS[1::2]:
        clump(values, spot, chance)


def straw(values, ledge, chance):
    left, right, row, tall = ledge
    for x in range(left, right):
        thick = 1 - abs(2 * (x - left) / (right - left) - 1) ** 3
        if chance.random() < 0.85 * thick:
            high = int(chance.integers(1, tall + 1))
            lean = int(chance.choice((-1, 0, 1)))
            for up in range(high):
                dot(values, x + (lean if up > high // 2 else 0), row - 1 - up, 0.6 + 2.6 * up / tall + chance.uniform(0, 0.8), STRAW)

        # and a few blades down over the edge
        if chance.random() < 0.3 * thick:
            for down in range(int(chance.integers(1, 4))):
                dot(values, x, row + down, 1.6 - down * 0.5, STRAW)


def loose(values, spot, lit, chance):
    """one brick as it came to rest: flat, on its end, or tipped; only its far sides are lined"""
    x, y = spot
    way = chance.choice(('flat', 'flat', 'flat', 'flat', 'end', 'left', 'right'))
    wide, tall = {'flat': (int(chance.integers(5, 9)), 3), 'end': (3, 5)}.get(way, (6, 3))
    tone = lit + chance.choice((-0.7, 0, 0.2, 0.7))
    for column in range(wide + 1):
        tip = {'left': column // 2, 'right': (wide - column) // 2}.get(way, 0)
        for up in range(-1, tall):
            if column == wide or up == -1:
                dot(values, x + column, y - up - tip, max(0.4, tone - 2.8), CLAY)
                continue

            step = tone + (1.3 if up == tall - 1 else 0) + (0.5 if column == 0 else 0) - (0.9 if up == 0 else 0)
            dot(values, x + column, y - up - tip, step, CLAY)


def drift(values, line, foot, seed, lit=(4.0, 2.0)):
    """brick heaped under `line` [(x, top)], the lowest laid first, sunk in dust"""
    chance = np.random.default_rng(seed)
    xs, tops = zip(*line)
    for x in range(xs[0] + 4, xs[-1] - 3):
        for y in range(round(np.interp(x, xs, tops)) + 3, foot + 1):
            dot(values, x, y, 1.4 - (x - xs[0]) / (xs[-1] - xs[0]), CLAY)

    for y in range(foot, min(tops) - 1, -3):
        x = xs[0] + int(chance.integers(0, 4))
        while x < xs[-1] - 4:
            top = np.interp(x + 3, xs, tops)
            if y - 2 >= top:
                share = (x - xs[0]) / (xs[-1] - xs[0])
                loose(values, (x, y), lit[0] + (lit[1] - lit[0]) * share - 0.02 * (y - top), chance)

            x += int(chance.integers(5, 8))
