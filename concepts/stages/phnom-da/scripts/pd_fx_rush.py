"""The flood where it runs: the torrent in the gully and the sluice's channel. Short steep waves that
lean and run to the LEFT, white on their heads, over streaked water. The loop carries every wave to
where the next one stood, so it runs on by itself; it tiles sideways.

    rush-0..3   256 x 76, the still water's level is row 18; mirror it to run to the right
"""
import numpy as np

from pd_fx_tools import FOAM, FRAMES, PEWTER, SILT, TURN, long_runs, picture, wavy

WIDTH = 256
HEIGHT = 76
LEVEL = 18
# where the waves stand as the loop starts, how tall they are and how far their backs run
WAVES = [(8, 9, 24), (36, 6, 18), (60, 11, 30), (96, 7, 18), (120, 10, 28), (152, 6, 20), (176, 12, 32), (212, 7, 18),
         (234, 8, 22)]


def waves_at(frame):
    share = frame / FRAMES
    found = []
    for i, (x, tall, back) in enumerate(WAVES):
        before_x, before_tall, before_back = WAVES[i - 1]
        before_x -= WIDTH if i == 0 else 0
        mix = [now + (before - now) * share for now, before in ((x, before_x), (tall, before_tall), (back, before_back))]
        found.append(mix)

    return found


def streaks(frame, seed=31):
    """The body, torn into long level streaks that slip to the left as the loop goes round."""
    down = (np.arange(HEIGHT) - LEVEL)[:, None]
    shape = (HEIGHT, WIDTH)
    depth = np.interp(down, [-8, 6, 22, 40, 58], [5.4, 4.8, 3.6, 2.8, 2.3]) + wavy(shape, 60, 4, seed) * 0.8
    colours = np.array(SILT, float)[np.clip(depth.round(), 0, 6).astype(int)]

    rng = np.random.default_rng(seed)
    for i in range(210):
        share = rng.random() ** 1.5
        y = LEVEL - 2 + int(share * (HEIGHT - LEVEL + 1))
        age = (rng.random() + frame / FRAMES) % 1
        half = rng.uniform(4, 13) * np.sin(np.pi * age)
        middle = rng.integers(WIDTH) - age * 30
        across = np.arange(round(middle - half), round(middle + half) + 1) % WIDTH
        pale = i % 3
        light = [PEWTER[2], SILT[6], PEWTER[1]][pale] if share < 0.45 else [PEWTER[0], SILT[4], SILT[1]][pale]
        if half > 1.5:
            colours[min(y, HEIGHT - 1), across] = light

    return colours


def lay_wave(pixels, wave):
    """One steep wave: a white lip thrown to the left over a dark hollow, a long back behind it."""
    x, tall, back = wave
    top = LEVEL - round(tall)
    rows = round(tall) + 3
    for row in range(rows):
        share = row / (rows - 1)
        lip = -3.4 * np.exp(-(((share - 0.2) / 0.16) ** 2)) - 4.5 * share**3
        left, right = round(x + lip), round(x + 2 + back * share**1.7)
        for column in range(left, right + 1):
            tone = wave_tone(column - left, right - column, row, share)
            pixels[top + row, column % WIDTH] = (*tone, 255)


def wave_tone(from_face, from_back, row, share):
    if row < 2 or (from_face < 4 and share < 0.32):
        return FOAM

    if from_face < 5 - 4 * share:
        return SILT[1]

    if from_face < 7 - 4 * share:
        return SILT[3]

    if from_back < 2 + 3 * share:
        return FOAM if share < 0.62 else PEWTER[3]

    return PEWTER[2] if from_back < 5 + 5 * share else (SILT[6] if row % 3 else SILT[5])


def lay_level(pixels, frame):
    """The torn line between the waves: white and grey runs that slip to the left."""
    froth = wavy((1, WIDTH), 9, 1, 90)[0] + 0.5 * np.sin(np.arange(WIDTH) * 2 * np.pi * 9 / WIDTH + TURN * frame)
    white = long_runs((froth > 0.1)[None], 3)[0]
    columns = np.arange(WIDTH)
    pixels[LEVEL, columns] = np.where(white[:, None], (*FOAM, 255), (*PEWTER[3], 255))
    pixels[LEVEL + 1, columns] = np.where(white[:, None], (*PEWTER[2], 255), (*PEWTER[0], 255))
    pixels[LEVEL - 1, columns[long_runs((froth > 0.7)[None], 3)[0]]] = (*FOAM, 255)


def throw_spray(pixels, frame, seed=77):
    """The lips break into flecks, two pixels each, falling ahead of the wave."""
    rng = np.random.default_rng(seed)
    for i, (x, tall, _) in enumerate(waves_at(frame)):
        for _ in range(3 if tall > 8 else 1):
            age = (rng.random() + frame / FRAMES) % 1
            column = int(x - 5 - rng.uniform(1, 5) * age)
            row = int(LEVEL - tall * (1.05 - age**2) - 1)
            for wide in range(2):
                if pixels[row, (column + wide) % WIDTH, 3] == 0:
                    pixels[row, (column + wide) % WIDTH] = (*(FOAM if wide else PEWTER[3]), 255)


def rush(frame):
    alpha = np.where(np.arange(HEIGHT)[:, None] >= LEVEL, 255.0, 0) * np.ones((1, WIDTH))
    pixels = np.dstack([streaks(frame), alpha])
    lay_level(pixels, frame)
    for wave in sorted(waves_at(frame), key=lambda one: one[1]):
        lay_wave(pixels, wave)

    throw_spray(pixels, frame)

    return picture(pixels)


def build():
    return {f'rush-{frame}': rush(frame) for frame in range(FRAMES)}
