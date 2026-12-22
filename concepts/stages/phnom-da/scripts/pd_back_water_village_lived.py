"""What tells the Stilt Village's far houses and plants from one another: the back house's mossy roof
with its crossed ridge ends, the lamplight in a room seen through its window, a banana in flower, a
young sugar palm."""
import numpy as np

from pd_back_water_far import sugar_palm
from pd_back_water_kit import picture_of, pixels_of
from pd_back_water_lit import ROOM
from pd_back_water_pieces import thing

POLE = [(58, 74, 78), (128, 136, 118), (170, 172, 146)]
MOSS = (92, 130, 90)
PALM = [(30, 52, 50), (52, 82, 66), (92, 118, 78), (140, 154, 100)]
LEAF = [(62, 68, 66), (92, 94, 86), (112, 112, 98)]
EDGE = (214, 158, 96)
BELL = [(66, 26, 44), (128, 48, 70), (176, 82, 92)]
# rows added over the ridge for the poles crossed on it
RISE = 9


def crossed(pixels, x, ridge):
    """Two poles crossed over the ridge's end, one a little longer than the other."""
    for side, tall in ((1, 9), (-1, 7)):
        for step in range(-6, tall):
            column, row = x + round(side * step * 0.62), ridge - step
            pixels[row, column] = (*POLE[2 if side > 0 else 1], 255)
            pixels[row, column + 1] = (*POLE[0], 255)


def tinted(pixels, row, column, colour, share):
    """Toward `colour` by `share` with the straw's own light and dark kept, so no moss goes flat."""
    spot = pixels[row, column]
    light = spot[:3].mean() / 132
    spot[:3] = spot[:3] * (1 - share) + np.array(colour) * light * share


def mossy(pixels, left, top, tall):
    """Moss down the roof from a leak at the ridge, wider and thinner the lower it runs."""
    rng = np.random.default_rng(15)
    for row in range(tall):
        middle = left + row * 0.3 + 1.6 * np.sin(row / 5)
        half = 1.6 + 5.5 * (row / tall) ** 0.7
        for x in range(round(middle - half), round(middle + half) + 1):
            if rng.random() < 0.9 - 0.62 * row / tall:
                tinted(pixels, top + row, x, MOSS, 0.8 if abs(x - middle) < half * 0.6 else 0.5)


def lived_roof(picture):
    pixels = pixels_of(picture)
    pixels = np.concatenate([np.zeros((RISE, *pixels.shape[1:]), pixels.dtype), pixels]).astype(float)
    mossy(pixels, 110, RISE + 5, 40)
    for x in (27, 143):
        crossed(pixels, x, RISE + 3)

    return picture_of(pixels)


def soft_panes(picture, boxes):
    """In each lit opening one round glow, brightest at the lamp, under a blind rolled half up: no
    bars of light that could be read as a letter."""
    pixels = pixels_of(picture)
    for left, top, right, bottom in boxes:
        wide, tall = right - left, bottom - top
        y, x = np.mgrid[0:tall, 0:wide]
        away = np.hypot((x - (wide - 1) / 2) / wide * 1.7, (y - tall * 0.48) / tall * 1.35)
        level = np.clip(np.round(4.2 - away * 3.9), 1, 4).astype(int)
        blind = max(2, tall // 6)
        level[:blind] = 1
        level[blind] = 0
        pixels[top:bottom, left:right, :3] = np.array(ROOM)[level]

    return picture_of(pixels)


def half_shut(picture, box):
    """A lit doorway with its lower leaf closed against the water: the light stands over the decks before it."""
    pixels = pixels_of(picture)
    left, top, right, bottom = box
    leaf = top + round((bottom - top) * 0.5)
    for x in range(left, right):
        tone = 0 if (x - left) % 4 == 3 else 1 + ((x - left) % 4 == 0)
        pixels[leaf:bottom, x, :3] = LEAF[tone]
    pixels[leaf, left:right, :3] = EDGE
    pixels[leaf + 1, left:right, :3] = LEAF[0]

    return picture_of(pixels)


def flowering(across):
    """A banana with its purple flower bell hung out under the bunch, turned the other way."""
    pixels = pixels_of(thing('banana-c', across))
    rows = ((1, 0, 0), (1, 0, 0), (1, 1, 0), (2, 1, 0), (2, 1, 1), (2, 1, 1), (2, 1, 0), (1, 0, 0))
    x, top = round(across * 0.3), round(pixels.shape[0] * 0.66)
    pixels[top:top + 4, x + 1] = (74, 96, 58, 255)
    for row, tones in enumerate(rows):
        for i, tone in enumerate(tones):
            if tone or row > 1:
                pixels[top + 4 + row, x + i] = (*BELL[tone], 255)

    return picture_of(pixels[:, ::-1])


def young_palm(across):
    return sugar_palm(3, across, across + 26, PALM, 3)
