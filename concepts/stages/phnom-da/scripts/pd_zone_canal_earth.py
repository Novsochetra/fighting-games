"""The old canal's banks are made of this: wet clay in uneven beds under a ragged lip of grass, for any
profile, with the light from the left; and the roots that hang from it."""
import numpy as np

from pd_back_water_fields import tones
from pd_fx_tools import wavy

CLAY = tones('2f3a3c', '434a48', '565953', '6c6b5e', '87816c', 'a69c7f')
GRASS = tones('405a4b', '587459', '769366', '9db57d')
ROOT = tones('2b3231', '5c5e52', '8f8c76')
WET = (190, 192, 172)


def profile(across, spots, seed, rough=0.7):
    """How high the ground stands at each column, through `spots` [column, height], a little uneven."""
    columns, heights = zip(*spots)
    chance = np.random.default_rng(seed)
    knots = np.arange(0, across + 6, 6)
    uneven = np.interp(np.arange(across), knots, chance.normal(0, rough, len(knots)))

    return np.maximum(0, np.round(np.interp(np.arange(across), columns, heights) + uneven)).astype(int)


def earth(pixels, tops, foot, seed, bare=()):
    """Clay from each column's height down to row `foot`, cut by the rain into gullies, stones and roots
    in it, grass on it but between the columns of `bare`."""
    across = len(tops)
    beds = wavy((64, across), 15, 2.4, seed)
    gullies = wavy((64, across), 3.4, 30, seed + 1)
    slope = np.gradient(np.convolve(np.pad(tops, 3, 'edge'), np.ones(7) / 7, 'valid'))
    for x, tall in enumerate(tops):
        for down in range(tall):
            row = foot - tall + down
            light = 2.7 + beds[row % 64, x] * 0.8 + gullies[row % 64, x] * 1.3
            light += np.clip(slope[x], -0.8, 0.8) * 1.6 - 1.3 * down / max(tall, 6)
            pixels[row, x] = (*CLAY[int(np.clip(round(light), 0, 5))], 255)

    chance = np.random.default_rng(seed)
    for _ in range(across // 9):
        x = int(chance.integers(2, across - 4))
        if tops[x] > 7 and tops[x + 2] > 7:
            stone(pixels, (x, foot - int(chance.integers(2, tops[x] - 4))), int(chance.integers(2, 5)))
    for x, tall in enumerate(tops):
        if tall > 1 and not any(first <= x < last for first, last in bare):
            grass(pixels, (x, foot - tall), chance)


def stone(pixels, corner, wide):
    """A stone bedded in the bank, its top lit and its shade under it."""
    x, row = corner
    pixels[row - 1, x:x + wide] = (*CLAY[5], 255)
    pixels[row, x:x + wide] = (*CLAY[3], 255)
    pixels[row + 1, x:x + wide + 1] = (*CLAY[0], 255)


def grass(pixels, top, chance):
    x, row = top
    deep = int(chance.integers(1, 4)) + 3 * (chance.random() < 0.12)
    for down in range(-int(chance.choice((0, 0, 1, 2))), deep):
        tone = 3 if down < 0 else 2 if down == 0 else 1 if down < deep - 1 else 0
        if 0 <= row + down < pixels.shape[0]:
            pixels[row + down, x] = (*GRASS[tone - (chance.random() < 0.3 and tone > 0)], 255)


def hanging(pixels, x, top, long, chance):
    """A root hung over the hollow, or down the face, its end free."""
    column = x
    for step in range(long):
        if step % 3 == 2:
            column += int(chance.integers(-1, 2))
        if 0 <= column < pixels.shape[1] and top + step < pixels.shape[0]:
            pixels[top + step, column] = (*ROOT[2 if step < long * 0.6 else 1], 255)


def wet_line(pixels, foot, seed):
    """The pale line the flood keeps wet along a bank's foot, in pieces."""
    chance = np.random.default_rng(seed)
    x = 0
    while x < pixels.shape[1]:
        run = int(chance.integers(3, 12))
        for column in range(x, min(x + run, pixels.shape[1])):
            if pixels[foot - 1, column, 3]:
                pixels[foot - 1, column] = (*WET, 255)
        x += run + int(chance.integers(2, 9))
