"""The dust that lies low before the Dry Forest's road: banks apart from each other, each of three clean steps with
a torn rim, one lying on the next. The strip runs round, so its two ends meet.

    fo-dust-low.png

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_lowdust.py
"""
import numpy as np

from sp_zone_forest_ink import saved

WIDTH, ROWS = 1344, 24
TONES = [(206, 188, 146), (226, 210, 168), (242, 230, 194)]
# (its middle, half its width, how high it stands)
BANKS = [(70, 104, 9), (330, 84, 13), (560, 64, 7), (770, 116, 11), (1010, 58, 8), (1200, 92, 12)]
# each step's share of the bank under it, across and up
STEPS = [(1.0, 1.0), (0.72, 0.62), (0.4, 0.3)]


def torn(xs, seed):
    """an uneven rim: long swells with small tufts on them, the same at both ends of the strip"""
    turn = xs / WIDTH * 2 * np.pi

    return 1.4 * np.sin(23 * turn + seed) + 1.1 * np.sin(61 * turn + seed * 2.3) + 0.8 * np.sin(131 * turn + seed * 1.7)


def low_dust():
    array = np.zeros((ROWS, WIDTH, 4), np.uint8)
    xs, ys = np.arange(WIDTH), np.arange(ROWS)[:, None]
    for number, (middle, half, tall) in enumerate(BANKS):
        for step, (across, up) in enumerate(STEPS):
            along = np.abs((xs - middle - step * 7 + WIDTH / 2) % WIDTH - WIDTH / 2) / (half * across)
            crest = tall * up * np.clip(1 - along ** 2, 0, 1) ** 0.8 + torn(xs, number + step * 3) * (along < 1) * (0.8 - 0.2 * step)
            array[(ROWS - ys <= crest) & (along < 1)] = (*TONES[step], 255)

    return array


if __name__ == '__main__':
    saved(low_dust(), 'fo-dust-low.png')
