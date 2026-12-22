"""The reeds that stand in the water nearest the eye: three clumps, almost silhouettes, each on its last
row (`reed-clump-a..c`)."""
import numpy as np

from pd_fx_tools import TURN, picture

REED = [(24, 32, 28), (36, 50, 38), (56, 74, 48), (92, 104, 62)]
PLUME = [(96, 70, 42), (142, 106, 62), (184, 146, 90)]
# how many blades each has, how tall, and its plumes
CLUMPS = [(9, 30, 2), (8, 26, 1), (11, 34, 3)]


def blade(pixels, root, tip, frame, tones):
    """One leaf from the root's row up to its tip, thick at the foot, its tip nodding."""
    foot_x, foot_y = root
    tip_x, tip_y, when = tip
    nod = np.sin(TURN * frame + when) * 1.3
    steps = max(foot_y - tip_y, 1)
    last = foot_x
    for step in range(steps + 1):
        share = step / steps
        x = round(foot_x + (tip_x - foot_x) * share**2.1 + nod * share**2)
        y = foot_y - step
        for column in range(min(last, x), max(last, x) + (2 if share < 0.45 else 1)):
            pixels[y, column % pixels.shape[1]] = (*tones[1 if column > x else 0], 255)

        last = x + np.sign(last - x)

    return round(tip_x + nod), tip_y


def clump(pixels, spot, frame, seed):
    middle, blades, tall, plumes = spot
    rng = np.random.default_rng(seed)
    foot = pixels.shape[0] - 1
    for i in range(blades):
        lean = (i - (blades - 1) / 2) / blades * 2
        reach = tall * (1 - 0.45 * abs(lean)) * rng.uniform(0.75, 1)
        root = (middle + round(lean * 4), foot)
        tip = (middle + lean * tall * 0.55 + rng.uniform(-2, 2), round(foot - reach), rng.uniform(0, 2))
        blade(pixels, root, tip, frame, (REED[1 + (i % 3 == 0)], REED[0]))

    for i in range(plumes):
        root = (middle + i * 3 - 2, foot)
        tip = (middle + (i - 0.8) * 7, foot - tall + i * 5, i * 0.7)
        x, y = blade(pixels, root, tip, frame, (REED[3], REED[1]))
        lay_plume(pixels, x, y)


def lay_plume(pixels, x, y):
    for row, (left, right) in enumerate([(0, 1), (-1, 1), (-1, 1), (-1, 2), (0, 1), (0, 1)]):
        for column in range(left, right):
            tone = PLUME[2] if column == left else PLUME[1 if row < 4 else 0]
            if 0 <= y + row - 2:
                pixels[y + row - 2, (x + column) % pixels.shape[1]] = (*tone, 255)


def lone(spot, seed):
    image = np.zeros((44, 512, 4))
    clump(image, (60, *spot), 0, seed)
    found = picture(image)

    return found.crop(found.getchannel('A').getbbox())


def build():
    spots = (('a', CLUMPS[0], 50), ('b', CLUMPS[1], 52), ('c', CLUMPS[2], 53))

    return {f'reed-clump-{letter}': lone(spot, seed) for letter, spot, seed in spots}
