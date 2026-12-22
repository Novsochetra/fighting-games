"""The market's water jars that a raider hides behind: three of them, each its own height and width
with its own rim, one with a wooden lid, the shortest cracked and chipped, wet on the storm's side.
Their glaze is wood ash's grey-brown: a raider's hood and skin are red-brown, and he stands before them."""
import numpy as np

from pd_zone_village_matter import blank, box, inked, lay

GLAZE = [(28, 28, 30), (48, 48, 48), (72, 70, 66), (96, 92, 84), (122, 116, 104), (148, 142, 126),
         (184, 178, 158)]
WET = (198, 212, 212)
# where the glaze ran thin the clay shows through it
BARE = [(62, 48, 44), (88, 68, 58), (112, 88, 74)]
LID = [(46, 36, 34), (86, 68, 52), (124, 100, 74), (160, 134, 100)]


def profile(height, belly, neck):
    """Half the jar's width on each row: a rim, a short neck, the shoulder out to the belly a third
    of the way down, then in again to a foot two thirds as wide."""
    halves = []
    for y in range(height):
        share = y / max(1, height - 1)
        if y < 2:
            halves.append(neck + 1)
        elif y < 4:
            halves.append(neck)
        elif share < 0.38:
            halves.append(neck + (belly - neck) * np.sin(np.pi / 2 * (share - 4 / height) / (0.38 - 4 / height)))
        else:
            halves.append(belly - (belly * 0.36) * ((share - 0.38) / 0.62) ** 1.6)

    return np.round(halves).astype(int)


def jar(width, height, seed, crack=False):
    """One jar, lit from the left: a round shade across it, a wet rim on its left edge, a glint on
    its shoulder, darker toward its foot."""
    canvas = blank(width, height)
    middle = (width - 1) / 2
    halves = profile(height, (width - 2) / 2, max(2, round(width * 0.2)))
    for y, half in enumerate(halves):
        for x in range(round(middle - half), round(middle + half) + 1):
            across = (x - middle) / max(1, half)
            level = 4.3 - 2.3 * across + 0.5 * np.sqrt(max(0.0, 1 - across ** 2)) - 1.8 * (y / height) ** 2
            level -= (1.5 if y in (2, 3) else 0) + (0.9 if across > 0.62 else 0)
            # a checker where two tones meet, so the jar turns round instead of in stripes
            step = int(level) + (1 if level % 1 > (0.62 if (x + y) % 2 else 0.38) else 0)
            canvas[y, x] = (*GLAZE[int(np.clip(step, 0, len(GLAZE) - 1))], 255)
        if 0.24 * height < y < 0.6 * height:
            canvas[y, round(middle - half)] = (*WET, 255)
    bare_foot(canvas, halves, seed)
    box(canvas, round(middle - halves[0]), 0, round(middle + halves[0]) + 1, 1, GLAZE[6])
    box(canvas, round(middle - halves[0]), 1, round(middle + halves[0]) + 1, 2, GLAZE[3])
    shoulder = round(height * 0.22)
    for y in range(shoulder, shoulder + 3):
        canvas[y, round(middle - halves[y] * 0.45)] = (*WET, 255)
    if crack:
        cracked(canvas, np.random.default_rng(seed), middle, halves)

    return inked(canvas)


def bare_foot(canvas, halves, seed):
    """The glaze stops short of the foot in runs, and the clay shows under them."""
    height, middle = len(halves), (canvas.shape[1] - 1) / 2
    for y in range(round(height * 0.8), height):
        half = halves[y]
        for x in range(round(middle - half), round(middle + half) + 1):
            if y > height * 0.88 + 1.6 * np.sin(x * 0.55 + seed) + 0.8 * np.sin(x * 1.7):
                canvas[y, x] = (*BARE[2 if x < middle - half * 0.3 else 1 if x < middle + half * 0.4 else 0], 255)


def cracked(canvas, rng, middle, halves):
    """A crack down from the rim, and a bite out of the rim on its right."""
    x = round(middle + 1)
    for y in range(2, round(len(halves) * 0.62)):
        x += int(rng.choice([-1, 0, 0, 1]))
        canvas[y, x] = (*GLAZE[0], 255)
        canvas[y, x - 1] = (*GLAZE[5], 255)
    right = round(middle + halves[0])
    canvas[0:2, right - 2:right + 1] = 0


def lid(width):
    out = blank(width, 4)
    for y, (inset, tone) in enumerate(((3, 3), (1, 2), (0, 1), (1, 0))):
        box(out, inset, y, width - inset, y + 1, LID[tone])
    box(out, width // 2 - 1, 0, width // 2 + 1, 1, LID[3])

    return inked(out, 'lrt')


def wet_jars():
    """Three jars on the market deck, the tallest in the middle for the heron to stand on."""
    canvas = blank(58, 40)
    lay(canvas, jar(24, 38, 3), 18, 0)
    lay(canvas, jar(21, 28, 5), 0, 10)
    lay(canvas, lid(15), 3, 7)
    lay(canvas, jar(16, 22, 7, crack=True), 41, 16)
    canvas[38, 2:56] = (12, 16, 20, 150)
    canvas[39, 4:54] = (12, 16, 20, 90)

    return canvas
