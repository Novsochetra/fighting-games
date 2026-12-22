"""What has grown on the old canal's water gate: the roots of the fig on the tall pier (`pd_zone_canal_fig.py`),
creepers hung from the kerbs, ferns and moss in the joints. Light from the left."""
import numpy as np

from pd_back_water_fields import tones
from pd_zone_canal_things import curve

ROOT = tones('2c2a2b', '55534b', '84806f', 'aaa48c')
LEAF = tones('1d2c22', '2d4530', '46643c', '6c8a4a')


def root(pixels, points, thick):
    path = curve(points)
    for step, (x, y) in enumerate(path):
        wide = max(1, round(thick * (1 - 0.7 * step / len(path))))
        for across in range(wide):
            tone = 3 if across == 0 else 1 if across == wide - 1 else 2
            if 0 <= y < pixels.shape[0] and 0 <= x + across < pixels.shape[1]:
                pixels[y, x + across] = (*ROOT[tone], 255)
        side = x + wide
        if 0 <= side < pixels.shape[1] and pixels[y, side, 3] and 0 <= y < pixels.shape[0]:
            pixels[y, side, :3] = (pixels[y, side, :3] * 0.6).astype(np.uint8)


def creeper(pixels, x, top, long, chance):
    """A strand of small leaves in ones and twos, slack to the right of where it hangs from."""
    column = x
    for step in range(long):
        if step and chance.random() < 0.22:
            column += int(chance.choice((-1, 1, 1)))
        tone = 3 if chance.random() < 0.25 else 2 if step % 3 else 1
        for across in range(1 + (step % 3 == 1)):
            if top + step < pixels.shape[0] and column + across < pixels.shape[1]:
                pixels[top + step, column + across] = (*LEAF[tone], 255)
        if step % 4 == 2 and column > 0:
            pixels[top + step, column - 1] = (*LEAF[2], 255)


def tuft(pixels, x, foot, chance, tall=6):
    """Grass and fern in a joint: blades leaning out from one root."""
    for blade in range(-3, 4):
        height = tall - abs(blade) + int(chance.integers(-1, 2))
        for step in range(max(1, height)):
            column = x + round(blade * (step / max(1, height)) ** 1.4)
            if 0 <= foot - step and 0 <= column < pixels.shape[1]:
                pixels[foot - step, column] = (*LEAF[3 if step > height * 0.6 and blade < 1 else 2 if step > 1 else 1], 255)


def moss(pixels, mask, spot, chance):
    x, y, across, down = spot
    for _ in range(across * down // 3):
        row, column = y + int(abs(chance.normal(0, down / 2))), x + int(chance.normal(0, across / 2))
        if 0 <= row < pixels.shape[0] and 0 <= column < pixels.shape[1] and mask[row, column]:
            pixels[row, column, :3] = LEAF[2 if chance.random() < 0.6 else 1]


def grown_over(pixels, mask, tops, chance):
    low, high = tops
    for spot in ((16, low + 9, 14, 9), (88, low + 9, 12, 12), (150, high + 60, 10, 14), (30, low + 48, 8, 12)):
        moss(pixels, mask, spot, chance)

    for x, top, long in ((9, low + 5, 26), (13, low + 6, 13), (82, low + 5, 17), (97, low + 5, 31), (93, low + 6, 12),
                         (172, high + 5, 22), (111, low + 27, 14)):
        creeper(pixels, x, top, long, chance)

    for x, foot, tall in ((24, low, 6), (71, low, 5), (108, low + 7, 7), (113, low + 15, 5), (146, high, 5)):
        tuft(pixels, x, foot, chance, tall)
