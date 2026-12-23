"""The Ap's own light: the glow behind her, the ribbon that hangs under her in a running wave, its stub
when a thorn has caught it, and the sweep of her hair. What she does with it is in bm_fx_ap_moves.py.
Light only: nothing here is a face, a neck or a body."""
import numpy as np

from bm_fx_her import STEPS
from bm_fx_strokes import stroke, tapered, walked
from bm_fx_tools import lit_by, loop_of, on_grid, rough

RIBBON = (30, 124)
# what each step of her glow adds, from the rim in: laid on her dusk they climb from the deep of her own
# light to its jade. They hold little red, or a green sky turns them to milk
GLOW = np.array([
    (0, 0, 0), (4, 18, 9), (8, 33, 18), (14, 50, 28), (24, 70, 41), (38, 92, 56), (56, 114, 74), (80, 132, 96), (100, 150, 114),
])
# threads of it the air draws off behind her, no two alike: (where they leave its body in degrees, how far
# out, which way they go, how long, how much they bend, how strong)
LOOSE = ((118, 0.72, 156, 36, 0.4, 0.17), (158, 0.72, 184, 24, -0.4, 0.12), (218, 0.66, 168, 30, 0.6, 0.16),
         (252, 0.76, 200, 40, 0.35, 0.17), (72, 0.84, 150, 26, 0.5, 0.12), (300, 0.86, 206, 24, -0.4, 0.1))


def glow(size, seed):
    """No ring and no compass circle: one long fall-off, its rim lumpy and its body a little cloudy."""
    x, y = on_grid(size, size)
    turn, reach = np.arctan2(y, x), size * 0.45
    lumps = 1 + 0.025 * np.sin(3 * turn + 1) + 0.02 * np.sin(5 * turn + 2.2) + 0.015 * np.sin(9 * turn)
    far = np.hypot(x, y) / (reach * lumps) + 0.035 * rough(size, size, (size / 7, size / 11), seed)
    # her head stands before the middle of it, so it is bright well out from there
    cover = np.clip(1 - far ** 1.65, 0, 1) ** 1.1
    for leaves, out, way, long, bend, bright in LOOSE:
        cover = cover + bright * thread(size, (np.radians(leaves), reach * out), np.radians(way), long * size / 104, bend)

    return lit_by(cover, GLOW)


def thread(size, leaves, way, long, bend):
    """It leaves her light and wavers off, thinner and thinner."""
    turn, out = leaves
    start = (size - 1) / 2 + np.cos(turn) * out, (size - 1) / 2 - np.sin(turn) * out
    x, y = walked(start, way + bend * np.sin(np.linspace(0, 4, 70)), long / 70)

    return stroke((size, size), x, y, size / 58 * tapered(70, 0.35, 0.4), tapered(70, 0.4, 0.45))


def runs(along, phase, long):
    """0 to 1 along a line of light: its bright heart, broken into runs of uneven length that slide down it."""
    return np.clip(1.1 * np.sin(along * 2 * np.pi / long - phase) + 0.8 * np.sin(along * 2 * np.pi / (long * 0.61) - phase + 1), 0, 1)


def ribbon(phase, height=RIBBON[1]):
    """It comes to a point at its top, or it would end there like a sawn tube: under her light it widens,
    swells and thins, and frays into three strands that go out one by one."""
    row = np.arange(height, dtype=float)
    down = row / height
    middle = (RIBBON[0] - 1) / 2 + np.sin(down * 6.6 - phase) * 7.2 * down ** 0.75
    swell = 0.78 + 0.3 * np.sin(down * 19 - phase) + 0.14 * np.sin(down * 41 - 2 * phase + 1)
    half = 0.3 + 3 * np.clip(row / 26, 0, 1) ** 0.8 * (1 - down) ** 0.75 * swell
    comes = np.clip(row / 14, 0, 1) ** 0.8
    bright = (0.52 + 0.2 * runs(row, phase, 21)) * comes * (1 - down) ** 0.32 * np.clip((0.9 - down) * 5, 0, 1)
    cover = stroke(RIBBON, middle, row, half, bright)
    apart, fraying = 13 * np.clip(down - 0.36, 0, 1) ** 1.25, np.sin(down * 11 - phase)
    for side, long, thick in ((-1, 0.94, 0.5), (1, 1.0, 0.6)):
        lit = 0.46 * np.clip((down - 0.32) * 5, 0, 1) * np.clip((long - down) * 2.4, 0, 1)
        cover = np.maximum(cover, stroke(RIBBON, middle + side * apart + fraying * side, row, thick, lit))

    return lit_by(cover, STEPS, seam=2)


def stub(phase):
    """The ribbon snapped short: from the same point it frays at once into tips that lash about, and beads
    of it fall away and go out."""
    size, middle = (24, 42), 11.5
    cover = np.zeros(size[::-1])
    down = np.linspace(0, 1, 60)
    for bears, long, thick, bright in ((0.0, 28, 2.6, 0.7), (-7, 23, 1.1, 0.56), (7, 19, 1.0, 0.54), (3, 33, 0.7, 0.46)):
        apart = np.clip(down - 0.22, 0, 1) ** 1.3 / 0.72
        x = middle + bears * apart + 2.8 * down * np.sin(down * 5.5 - phase + bears)
        half = np.maximum(0.35, thick * np.clip(down / 0.3, 0.1, 1) * (1 - down) ** 0.7)
        cover = np.maximum(cover, stroke(size, x, down * long, half, bright * np.clip(down * 5, 0.2, 1) * (1 - 0.6 * down)))

    turn = phase / (2 * np.pi)
    for i in range(4):
        fall = (turn + i / 4) % 1
        row, column = round(25 + fall * 15), round(middle + (i - 1.5) * 3.4 * (0.6 + fall))
        cover[row - 1:row + 1, column] = np.maximum(cover[row - 1:row + 1, column], 0.68 * (1 - fall) + 0.12)

    return lit_by(cover, STEPS, seam=2)


def pictures():
    return {
        'ap-disc': glow(104, 5),
        'ap-disc-small': glow(64, 9),
        'ap-ribbon': loop_of(6, ribbon),
        'ap-stub': loop_of(4, stub),
    }
