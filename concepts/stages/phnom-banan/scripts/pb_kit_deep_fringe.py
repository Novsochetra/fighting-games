"""What hangs under the Deep's roofs (`fringe-pb-deep`): heavy folds of slate broken off on every slant,
with ledges a bat can hold on to; a few long stone teeth; here and there pale stone that water left."""
import numpy as np

from pb_kit_cave_matter import calmed, line, paint, stacked
from pb_kit_deep_edges import chips, jagged

WIDE, TALL = 432, 47
# (middle, half its width, how far down it may reach) of each heavy fold; what lies between hangs low
MASSES = ((30, 30, 29), (88, 20, 14), (132, 26, 32), (186, 16, 12), (236, 34, 27), (292, 14, 17), (334, 24, 31), (392, 28, 22))
# a tooth's middle, its length and half its width at the root
TEETH = ((17, 36, 5), (46, 27, 3.4), (120, 47, 6.4), (141, 34, 4), (226, 31, 4.4), (248, 42, 5.6), (328, 40, 5.4), (347, 29, 3.4), (405, 27, 4), (290, 24, 3.4))
VEINS = ((24, 21), (127, 29), (238, 22), (337, 25), (386, 16))
FOLDS = dict(slant=-24, spread=16, thick=(4, 5, 7, 10, 14), lengths=(8, 26), base=3.2, own=0.4, body=0.5)


def reach():
    x, out = np.arange(WIDE), np.full(WIDE, 6.0)
    for middle, half, down in MASSES:
        far = np.abs((x - middle + WIDE / 2) % WIDE - WIDE / 2)
        out = np.maximum(out, down * np.clip(1 - (far / (half * 1.15)) ** 2.4, 0, 1) ** 0.55)

    return out


def mass(seed, share, rough, dark):
    """The rock itself, broken off along a jagged line that a fold's reach stretches: every face of the
    line that looks left has a lit edge, every one that looks right is in the dark."""
    deep = reach()
    rock, piece = chips((WIDE, 48), (24, 17), seed, FOLDS)
    line_ = jagged(WIDE, seed + 5, (2, 3, 4, 6, 9), (1.2, 5))
    down = 4 + deep * share * (1 + rough * line_) + line(WIDE, 3, seed + 6)
    # the longest are drawn in, never cut: a row of stumps at one height is no rock
    down = np.where(down > 30, 30 + (down - 30) * 0.45, down).clip(5, TALL - 3)
    rows = np.arange(TALL)[:, None]
    up, lean = down[None] - rows, np.clip((np.roll(down, -1) - np.roll(down, 1)) * 0.6, -1.3, 1.6)
    tones = rock[:TALL] - np.interp(rows / down[None], (0, 0.3, 0.7, 1), (0.5, 0.7, 1.5, 2.4)) - dark
    tones += np.where(up < 2.5, lean[None], 0)

    return np.where(up > 0, tones, np.nan), piece[:TALL]


def tooth(tones, x, long, half, random):
    """A long stone tooth: straight and faceted, its left face lit, its right in the dark, ringed."""
    lean, ridge = random.uniform(-1.5, 1.5), random.uniform(-0.15, 0.2)
    for y in range(3, min(TALL, long)):
        share = y / long
        wide = half * (1 - share) ** 0.95 + 0.45
        middle = x + lean * share
        for column in range(int(np.floor(middle - wide)), int(np.ceil(middle + wide)) + 1):
            across = (column + 0.5 - middle) / wide
            if abs(across) <= 1:
                tone = np.interp(across, (-1, -0.6, ridge, ridge + 0.05, 1), (5.2, 4.3, 3.5, 2.2, 0.9))
                tones[y, column % WIDE] = tone - share * 0.5 - 0.7 * ((y + column // 3) % 8 == 5)


def vein(tones, x, long, random):
    """Pale stone run down over the slate in a few threads, each its own length."""
    for thread in (-2, 0, 1, 3):
        reach_ = long * random.uniform(0.35, 1)
        for y in range(int(random.integers(3, 7)), int(reach_)):
            column = int(x + thread + 0.9 * np.sin(y * 0.16 + x + thread * 0.3))
            tones[y, column % WIDE] = 5.8 - (thread > 0) * 0.9 - y / reach_ * 1.3 + 0.8 * (y % 7 == 3)


def ragged(tones, seed):
    """The first rows are uneven, so the strip has no edge of its own against the rock over it."""
    start = (2.4 + jagged(WIDE, seed) * 1.8 + line(WIDE, 14, seed + 1) * 1.4).clip(0, 5)

    return np.where(np.arange(TALL)[:, None] >= start[None], tones, np.nan)


def hanging(ramps):
    random = np.random.default_rng(12)
    back, front = mass(23, 1.0, 0.42, 1.2), mass(17, 0.62, 0.5, 0)
    teeth, veins = np.full((TALL, WIDE), np.nan), np.full((TALL, WIDE), np.nan)
    for x, long, half in TEETH:
        tooth(teeth, x, long, half, random)
    for x, long in VEINS:
        vein(veins, x, long, random)

    warm = lambda piece, share: np.random.default_rng(6).uniform(0, 1, 512)[piece] < share
    stone = ramps['stone']

    return stacked(
        paint(ragged(calmed(back[0]), 1), stone, warm(back[1], 0.3) * 1), paint(teeth, stone),
        paint(ragged(calmed(front[0]), 3), stone, warm(front[1], 0.35) * 1), paint(veins, ramps['pale']),
    )
