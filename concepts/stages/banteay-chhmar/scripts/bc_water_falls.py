"""The causeway's spillway: the high water of the moat behind the broken wall pours through three of
its arches. Each picture lies just behind the wall's layer (`causeway-near`), so only what its arch
opens shows: the held water and its lit edge, the worn sill, the curtain, the heap of foam where it
lands and its broken image under it.

    fx/bc-arch-<a..c>-0..3   the three falls, rows 90 to 176 of the layer's picture

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_water_falls.py
"""
import numpy as np

from bc_water_tools import keep_all, long_runs, picture, wavy

FRAMES = 4
# hazed a little, as the wall stands a long way off
WHITE, FOAM, LIGHT, MID = (246, 248, 232), (216, 238, 224), (172, 214, 204), (118, 174, 170)
HELD = [(206, 228, 206), (116, 166, 158), (92, 146, 146), (74, 126, 134)]
SILL = [(224, 214, 176), (148, 136, 104), (78, 82, 78)]
ROWS = 86
# rows in the picture: the held water's line, the sill, the foot of the fall
HIGH, LIP, FOOT = 8, 17, 58
ARCHES = {'a': (36, 1), 'b': (38, 2), 'c': (36, 3)}


def held(out, frame, seed):
    """Still water standing behind the wall, seen edge on: a lit line, then level strokes."""
    width = out.shape[1]
    out[HIGH:LIP, :] = (*HELD[2], 255)
    out[HIGH + 5:LIP, :] = (*HELD[3], 255)
    out[HIGH, :] = (*HELD[0], 255)
    for row in range(HIGH + 2, LIP, 2):
        lie = wavy((1, width), 9, 1, seed + row)[0]
        dash = long_runs(np.roll(lie, frame * 2 + row) > 0.45, 3)[0]
        out[row, dash] = (*HELD[1 if row > HIGH + 2 else 0], 255)


def curtain(out, frame, seed):
    """The sheet of it: threads that run down, thin and dark at the sill, white and broken below."""
    width = out.shape[1]
    lie = wavy((24, width), 2.2, 9, seed)
    for row in range(LIP + 2, FOOT + 2):
        down = (row - LIP) / (FOOT - LIP)
        line = np.roll(lie, frame * 6, axis=0)[row % 24] + down * 1.1
        tones = np.where(line > 1.1, 0, np.where(line > 0.35, 1, np.where(line > -0.5, 2, 3)))
        colours = np.array([WHITE, FOAM, LIGHT, MID])[tones]
        alpha = np.where((tones == 3) & (down < 0.45), 150, 255)
        out[row, :, :3], out[row, :, 3] = colours, alpha

    out[LIP + 2:FOOT, 0] = out[LIP + 2:FOOT, -1] = 0


def sill(out, seed):
    width = out.shape[1]
    out[LIP - 1, :] = (*SILL[0], 255)
    out[LIP, :] = (*SILL[1], 255)
    out[LIP + 1, :] = (*SILL[2], 255)
    notch = long_runs(wavy((1, width), 4, 1, seed)[0] > 0.7, 3)[0]
    out[LIP - 1, notch] = (*WHITE, 255)
    out[LIP, notch] = (*FOAM, 255)


def heap(out, frame, seed):
    """Round heads of foam that rise and burst in turn, a low mist over them."""
    width = out.shape[1]
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:ROWS, 0:width]
    for i in range(width // 2):
        life = np.sin(np.pi * ((rng.random() + frame / FRAMES) % 1))
        x, y = rng.uniform(1, width - 2), FOOT + rng.uniform(-3, 2) - 2 * life
        reach = 1.2 + 2.4 * life * rng.random()
        ball = ((xs - x) ** 2 + ((ys - y) * 1.3) ** 2 <= reach**2) & (ys <= FOOT + 3)
        out[ball] = (*FOAM, 255)
        out[ball & (ys < y - reach * 0.3)] = (*WHITE, 255)

    for _ in range(width):
        x, up = int(rng.integers(width)), rng.random()
        y = FOOT - 4 - int(((up + frame / FRAMES) % 1) * 12)
        out[y, x] = (*WHITE, 200)


def image_under(out, frame, seed):
    """What the lake shows of it: broken pale strokes that thin out downward."""
    width = out.shape[1]
    out[FOOT + 4, :] = (*LIGHT, 255)
    for row in range(FOOT + 5, ROWS - 2, 2):
        down = (row - FOOT) / (ROWS - FOOT)
        lie = wavy((1, width), 6, 1, seed + row)[0]
        dash = long_runs(np.roll(lie, frame * 3 * (1 if row % 4 else -1)) > -0.2 + down, 2)[0]
        out[row, dash] = (*(FOAM if down < 0.4 else MID), int(230 - 160 * down))


def fall(width, seed, frame):
    out = np.zeros((ROWS, width, 4))
    held(out, frame, seed)
    curtain(out, frame, seed + 3)
    sill(out, seed + 5)
    image_under(out, frame, seed + 7)
    heap(out, frame, seed + 9)

    return picture(out)


def build():
    return {f'bc-arch-{name}-{frame}': fall(width, 40 * seed, frame)
            for name, (width, seed) in ARCHES.items() for frame in range(FRAMES)}


if __name__ == '__main__':
    keep_all(build())
    print('spillway written')
