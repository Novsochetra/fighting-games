"""What grows on the fallen blocks: moss that begins at the walk line and drips over the edge in locks,
here a long mat, there a tuft or no more than a joint full of it, and thin blades that stand on it."""
import numpy as np

from bm_kit_grass import WALK
from bm_kit_matter import noise


def lock(tones, spot, light, random, wrap=True):
    """One lock: (its middle, half its width, how far it hangs), thick at the walk line, drawn to a point
    a little to one side, lit on its left."""
    height, width = tones.shape
    middle, half, hang = spot
    lean, bow = random.uniform(-0.1, 0.1), random.uniform(1.4, 2.6)
    for row in range(int(np.ceil(hang))):
        share = row / hang
        thin = max(0.5, half * (1 - share ** bow))
        axis = middle + lean * row
        for column in range(int(np.floor(axis - thin + 0.5)), int(np.ceil(axis + thin - 0.5)) + 1):
            if not wrap and not 0 <= column < width:
                continue

            side = (column + 0.5 - axis) / max(thin, 0.8)
            tone = light - share * 2.3 - max(side, 0) * 1.1 + random.uniform(-0.25, 0.25)
            tones[WALK + row, column % width] = max(tone, 0.8)

    tip = WALK + int(np.ceil(hang)) - 1
    if tip < height and (wrap or 0 <= round(middle + lean * hang) < width):
        tones[tip, int(np.floor(middle + lean * (hang - 1))) % width] = 0.9


def locks_of(mat, random):
    """A mat's locks: (left, right, the hangs of its locks from left to right). They lap over each other,
    every second one behind its neighbours and darker."""
    left, right, hangs = mat
    apart = (right - left) / len(hangs)
    out = []
    for i, hang in enumerate(hangs):
        middle = left + (i + 0.5) * apart + random.uniform(-0.6, 0.6)
        out.append((i % 2, (middle, apart * random.uniform(0.62, 0.85), hang)))

    return sorted(out, key=lambda each: -each[0])


def body(tones, mat, light, random, wrap):
    """The thick of a mat behind its locks: up to seven rows, deepest in the middle."""
    left, right, hangs = mat
    width = tones.shape[1]
    for column in range(int(left), int(np.ceil(right))):
        across = (column + 0.5 - left) / (right - left) * 2 - 1
        deep = round((1 - abs(across) ** 3) * min(6, max(hangs) * 0.7) + random.uniform(0.2, 1.4))
        if wrap or 0 <= column < width:
            tones[WALK:WALK + deep, column % width] = light + 0.3 - np.arange(deep) * 0.5 - max(across, 0) * 0.5


def moss_top(width, mats, spec, seed, wrap=True):
    random = np.random.default_rng(seed)
    tones = np.full((32, width), np.nan)
    for mat in mats:
        locks = locks_of(mat, random)
        for behind, spot in locks:
            if behind:
                lock(tones, spot, spec['light'] - 1.2, random, wrap)

        body(tones, mat, spec['light'], random, wrap)
        for behind, spot in locks:
            if not behind:
                lock(tones, spot, spec['light'], random, wrap)

    grain = noise((max(width, 16), 32), (2.1, 1.6), seed + 1)[:, :width]
    tones += grain * spec['grain']
    walk_light(tones, mats, seed, wrap)

    return tones


def walk_light(tones, mats, seed, wrap):
    """The light along the walk line, the one thing a player has to read at once: strong on the crown of each
    mat, a step less between its locks, and nearly gone in the joint at either end, so it is no ruled line."""
    width = tones.shape[1]
    uneven = noise((max(width, 16), 16), (4.5, 16), seed + 2)[0, :width]
    for left, right, _ in mats:
        for column in range(int(left), int(np.ceil(right))):
            if not wrap and not 0 <= column < width:
                continue

            at, inward = column % width, min(column - left, right - 1 - column)
            light = 3 if inward < 1 else 4.2 if inward < 2.5 or uneven[at] < -0.45 else 5.2
            tones[WALK, at] = light
            tones[WALK + 1, at] = np.maximum(tones[WALK + 1, at], light - 1.2)


# small enough to have no name: blades from one root, tall and short
TUFTS = (
    ('..4.', '4.3.', '.33.'), ('.4', '3.', '32'), ('4..4', '.33.'), ('4.', '34', '.3'),
    ('.4..', '.3.4', '3.34', '.332'), ('4....', '.3..4', '.3.43', '.323.'),
)


def crowns(out, moss, mats, random):
    """Moss stands a pixel higher where it is thickest, in one or two low domes a mat."""
    width = moss.shape[1]
    for left, right, hangs in mats:
        x, stop = left + 1.5, right - 1.5
        while x < stop - 3 and max(hangs) > 5:
            long = min(random.uniform(5, 11), stop - x)
            for column in range(int(x), int(x + long)):
                if width > 16 or 0 <= column < width:
                    out[WALK - 1, column % width] = 4.6 - (column > x + long * 0.6) * 0.8

            x += long + random.uniform(3, 7)


def standing(moss, mats, places, seed):
    """What stands over the walk line: low domes, and (column, which of TUFTS)."""
    out = np.full_like(moss, np.nan)
    width = moss.shape[1]
    crowns(out, moss, mats, np.random.default_rng(seed))
    for column, which in places:
        for up, line in enumerate(reversed(TUFTS[which])):
            for across, mark in enumerate(line):
                if mark != '.' and (width > 16 or 0 <= column + across < width):
                    out[WALK - 1 - up, (column + across) % width] = float(mark)

    return out
