"""A Khmer tower of the temple across the moat, drawn course by course in flat tones: storeys that each
repeat the one under them smaller, a cornice between every two, a false door under its gable in the middle
of each face, little towers on the corners, a lotus over all. The sun is on its left; its right lies in
two flat tones of shade. It can be drawn from any distance: what is too small to draw is left out, so a
small one is as crisp as a great one."""
import numpy as np

from bm_inks import MOSS, STONE
from bm_scene_crossing_parts import picture

# the moat's stone with the step half way between every two of its own
FINE = np.array([STONE['moat'][i // 2] if i % 2 == 0 else (STONE['moat'][i // 2] + STONE['moat'][i // 2 + 1]) / 2
                 for i in range(15)]).round()
# a face steps back toward its corners: (from, to, tone) as shares of its half width
BAYS = ((-1.0, -0.74, 6.5), (-0.74, -0.42, 6.0), (-0.42, 0.42, 5.5), (0.42, 0.74, 3.0), (0.74, 1.01, 2.5))
# a corner tower's half widths from its tip down, by how tall it is
CORNERS = {3: (0, 1, 1), 4: (0, 1, 1, 1), 5: (0, 1, 1, 2, 2), 6: (0, 1, 1, 2, 2, 2), 7: (0, 1, 1, 2, 2, 3, 3), 8: (0, 1, 1, 2, 2, 3, 3, 3)}
# the lotus over all, broken at its tip: (half width, tone) from the top down
LOTUS_HEAD = ((1, 6), (2, 6.5), (2, 5.5), (1, 5), (3, 6.5), (4, 6), (5, 5.5), (5, 5), (4, 3), (6, 6.5), (7, 6), (8, 5.5), (8, 5), (6, 3))
# a gable's half widths from its tip down, a flame that swells over the door
FLAME = (0, 1, 1, 2, 3, 3, 4, 5, 5, 5)


def lay_row(tones, row, left, right, lit, shade, middle):
    """One level course, in the sun up to the tower's middle and a little over it."""
    turn = middle + round((right - left) * 0.14)
    if 0 <= row < tones.shape[0]:
        tones[row, left:max(left, min(turn, right))] = lit
        tones[row, max(left, min(turn, right)):right] = shade


def cornice(tones, middle, row, half, deep=3):
    """Courses that step out over the wall under them, and the shade they throw on it."""
    lay_row(tones, row, middle - half - 2, middle + half + 3, 7.0, 4.0, middle)
    if deep > 2:
        lay_row(tones, row + 1, middle - half - 1, middle + half + 2, 5.5, 3.0, middle)

    lay_row(tones, row + deep - 1, middle - half, middle + half + 1, 3.0, 2.5, middle)


def wall(tones, middle, rows, half):
    top, foot = rows
    for start, end, tone in BAYS:
        left, right = middle + round(start * half), middle + round(end * half)
        tones[top:foot, left:right] = tone
        # each step back is a line: of light on the sun's side, of shade on the other
        tones[top:foot, left] = tone + 0.5 if tone > 4 else 2.0
        if tone > 4:
            tones[top:foot, right - 1] = 4.0


def gable(tones, middle, row, half, tall):
    """The flame-shaped gable over a door: its left slope in the sun, a darker heart in it."""
    shape = np.interp(np.linspace(0, len(FLAME) - 1, tall), np.arange(len(FLAME)), FLAME) / FLAME[-1]
    for down in range(tall):
        reach = round(half * shape[down])
        tones[row + down, middle - reach:middle + reach + 1] = 5.5
        tones[row + down, middle + 1:middle + reach + 1] = 4.0
        heart = reach - 3
        if heart >= 0 and down < tall - 1:
            tones[row + down, middle - heart:middle + heart + 1] = 4.0
            tones[row + down, middle - heart] = 3.0

        tones[row + down, middle - reach] = 7.0
        tones[row + down, middle + reach] = 3.0 if reach else 7.0


def false_door(tones, middle, rows, half):
    """Stone leaves that never open, in their frame."""
    top, foot = rows
    tones[top:foot, middle - half:middle + half + 1] = 3.0
    tones[top:foot, middle] = 4.0
    tones[top:foot, middle - half - 1] = 6.5
    tones[top:foot, middle + half + 1] = 4.0


def corner_tower(tones, middle, foot, lit, tall=8):
    """One of the little towers on a storey's corners."""
    light, face, dark = (6.5, 5.5, 3.5) if lit else (4.0, 3.5, 2.5)
    for up, half in enumerate(reversed(CORNERS[min(8, max(3, tall))])):
        row = foot - up
        tones[row, middle - half:middle + half + 1] = face
        tones[row, middle - half] = light
        tones[row, middle + half] = dark if half else light

    if tall > 6:
        tones[foot - 3, middle - 2:middle + 3] = 3.0 if lit else 2.5


def storey(tones, middle, rows, half, deep=3):
    top, foot = rows
    wall(tones, middle, (top + deep, foot), half)
    cornice(tones, middle, top, half, deep)
    # a plinth under it, a string course over that
    lay_row(tones, foot - 1, middle - half, middle + half + 1, 4.5, 2.5, middle)
    if foot - top > 7:
        lay_row(tones, foot - 2, middle - half, middle + half + 1, 6.0, 3.5, middle)

    door = max(1, round(half * 0.13))
    tall = min(15, max(3, round((foot - top) * 0.62)))
    false_door(tones, middle, (top + deep + 2, foot), door)
    gable(tones, middle, top + deep * 2 - tall, door + min(4, max(2, round(tall * 0.36))), tall)


def crowned(tones, middle, head, crown):
    for i, (half, tone) in enumerate(crown):
        lay_row(tones, head + i, middle - half, middle + half + 1, tone, max(2.5, tone - 2.5), middle)


def tower(tones, middle, storeys, size=1.0):
    """`storeys` from the top one down: (first row, past its last, half width)."""
    deep = 3 if size > 0.7 else 2
    for number, (top, foot, half) in enumerate(storeys):
        storey(tones, middle, (top, foot), half, deep)
        if number + 1 == len(storeys):
            continue

        # on the cornice of the storey below stand its corner towers, before this one's wall
        ledge = storeys[number + 1][2]
        for share in (-0.98, -0.62, 0.62, 0.98):
            corner_tower(tones, middle + round(share * ledge), foot - 1, share < 0, min(round(8 * size), foot - top - 1))


def greened(tones, seed=3, often=0.16):
    """Where moss lies: in runs along the ledges the sun and the rain reach."""
    random = np.random.default_rng(seed)
    moss = np.full(tones.shape, np.nan)
    solid = ~np.isnan(tones)
    top = solid & ~np.pad(solid, ((1, 0), (0, 0)))[:-1]
    ledges = (tones == 7.0) & np.pad(tones != 7.0, ((1, 0), (0, 0)), constant_values=True)[:-1] | top
    for row in range(tones.shape[0] - 3):
        column = 0
        while column < tones.shape[1]:
            long = int(random.integers(3, 11))
            if random.uniform() < often:
                for x in range(column, min(tones.shape[1], column + long)):
                    if ledges[row, x]:
                        hang = int(random.integers(1, 4))
                        moss[row:row + hang, x] = np.where(solid[row:row + hang, x], 4 - (tones[row:row + hang, x] < 4.5), np.nan)

            column += long

    return moss


def in_stone(tones, moss=None):
    solid = ~np.isnan(tones)
    rgb = FINE[np.clip((np.nan_to_num(tones) * 2).round().astype(int), 0, len(FINE) - 1)]
    if moss is not None:
        rgb = np.where(np.isnan(moss)[..., None], rgb, MOSS['moat'][np.nan_to_num(moss).astype(int)])

    return picture(rgb, solid)
