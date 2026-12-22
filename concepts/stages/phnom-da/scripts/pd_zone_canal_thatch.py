"""Straw thatch for the old canal's low roofs, in long uneven strokes: bundles of one to three columns, each
its own tone and length, laid over one another in two courses, the hem ragged with gaps in it. No two
roofs are laid alike. Light from the left."""
import numpy as np


def bundles(across, chance):
    """[first column, columns wide, tone -1..1, how much longer than the rest]."""
    laid = []
    x = 0
    while x < across:
        wide = int(chance.choice((1, 1, 2, 2, 2, 3)))
        laid.append((x, min(wide, across - x), int(chance.choice((-1, 0, 0, 1))), int(chance.choice((-2, -1, 0, 0, 1, 2, 3)))))
        x += wide

    return laid


def course(pixels, corner, size, tones, chance):
    """One course of straw hanging from its corner: lighter at its shoulder, darker down, each bundle
    split at its tip."""
    (left, top), (across, tall) = corner, size
    for x, wide, own, longer in bundles(across, chance):
        end = min(x, across - x - wide)
        long = tall + longer - (2 if end < 3 else 0)
        slant = -1 if x < 4 else 1 if x > across - 6 else 0
        for row in range(long):
            share = row / max(long - 1, 1)
            tone = len(tones) - 2 - round(share * 1.6) + own
            for step in range(wide):
                split = row >= long - 2 and wide > 1 and step == wide - 1
                column = left + x + step + (slant if share > 0.5 else 0)
                if split or not 0 <= column < pixels.shape[1] or top + row >= pixels.shape[0]:
                    continue

                edge = -1 if step == wide - 1 and wide > 2 else 0
                pixels[top + row, column] = (*tones[int(np.clip(tone + edge, 0, len(tones) - 1))], 255)


def ridge(pixels, corner, across, tones):
    """The ridge cane that is walked on, tied down at uneven places."""
    left, top = corner
    for row, tone in enumerate((tones[-1], tones[-2], tones[1])):
        pixels[top + row, left:left + across] = (*tone, 255)


def ties(pixels, corner, columns, tones):
    left, top = corner
    for column, long in columns:
        pixels[top:top + long, left + column:left + column + 2] = (*tones[0], 255)
        pixels[top:top + long - 1, left + column] = (*tones[2], 255)


def thatch(pixels, corner, size, tones, seed, tied=()):
    """A roof `size` (across, tall) with its ridge on row corner[1]; its hem hangs a few rows lower."""
    chance = np.random.default_rng(seed)
    (left, top), (across, tall) = corner, size
    course(pixels, (left - 2, top + 2 + tall // 2 - 2), (across + 4, tall - tall // 2), tones, chance)
    course(pixels, (left - 1, top + 2), (across + 2, tall // 2 + 1), tones, chance)
    ridge(pixels, (left, top), across, tones)
    ties(pixels, (left, top), tied, tones)
