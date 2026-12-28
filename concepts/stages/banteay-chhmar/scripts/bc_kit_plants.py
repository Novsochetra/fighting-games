"""Plants that hang from a kit's edges or grow out of its joints: ferns and leafy
creepers. Each draws tones on a sheet that goes round sideways; the light is on the upper left."""
import numpy as np


def frond(out, root, turn, long, random, tone=3.6):
    """One frond of a fern: a stem that bends down as it goes, leaflets either side, longest near a
    third of the way and gone at the tip."""
    height, width = out.shape
    x, y = root
    slope = turn
    for step in range(long):
        share = step / long
        size = int(round(2.6 * np.sin(np.pi * min(1, share * 1.15 + 0.12))))
        for side in (-1, 1):
            for reach in range(1, size + 1):
                row, column = round(y + side * reach * abs(np.cos(slope)) + reach * 0.4), round(x - side * reach * np.sin(slope))
                if 0 <= row < height and (step + reach) % 2 == 0:
                    out[row, column % width] = tone - (0.9 if side > 0 else 0) - share * 0.6 + random.normal(0, 0.25)
        if 0 <= round(y) < height:
            out[round(y), round(x) % width] = tone + 0.9 - share * 1.2
        x, y = x + np.cos(slope), y + np.sin(slope)
        slope += (np.pi / 2 - slope) * 0.09


def fern(out, root, size, random, up=False):
    """Fronds from one root: arching out and hanging down, or up out of a joint and over."""
    turns = np.linspace(-0.15, np.pi + 0.15, 6) if not up else np.linspace(-0.35 * np.pi, -0.65 * np.pi, 4)
    for i in random.permutation(len(turns)):
        middle = abs(i - (len(turns) - 1) / 2) / (len(turns) / 2)
        long = int(size * random.uniform(0.75, 1.05) * (1 - 0.25 * middle))
        frond(out, root, turns[i] + random.uniform(-0.15, 0.15), long, random, 2.6 + 1.2 * (i % 2))


# a leaf of a creeper as it hangs off its stem: (down, out, how light)
LEAF = ((0, 1, 0.9), (0, 2, 0.4), (1, 1, 0.1), (1, 2, 0.7), (1, 3, -0.3), (2, 2, -0.9))


def creeper(out, x, long, random, top=1, tone=3.5):
    """A stem that sways, a hanging leaf to one side and then the other, smaller toward the tip."""
    height, width = out.shape
    sway, turn = random.uniform(0.5, 1.4), random.uniform(0, 6)
    side, wait = random.choice((-1, 1)), 0
    for y in range(top, min(top + long, height)):
        column = round(x + sway * np.sin(y * 0.24 + turn))
        share = (y - top) / long
        if np.isnan(out[y, column % width]) or out[y, column % width] < 1.6:
            out[y, column % width] = 1.5
        wait -= 1
        if wait > 0 or share > 0.94:
            continue

        for down, away, light in LEAF[:6 if share < 0.6 else 4 if share < 0.85 else 2]:
            if y + down < height:
                out[y + down, (column + side * away) % width] = tone + light - share * 1.1 + 0.4 * (side < 0)
        side, wait = -side, int(random.integers(2, 5))
