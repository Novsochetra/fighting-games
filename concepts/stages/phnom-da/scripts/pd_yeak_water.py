"""Water thrown up by the Yeak. A splash is a crown of jets and a spout a sheaf of them: each jet is
the water that left its spot over a few ticks, drawn where it has flown to, thick where it is young,
lit on its left, white at its tip, with loose drops ahead of it. All in the flood's few flat colours."""
from dataclasses import dataclass

import numpy as np

from pd_fx_tools import FOAM, PEWTER, SILT

PULL = 0.17


@dataclass
class Jet:
    x: float
    vx: float
    vy: float
    thick: float
    pours: float = 7
    born: float = 0
    # thrown up with air in it, torn into threads: a smooth brown jet of a splash reads as a log
    froths: bool = False

    def at(self, age):
        return self.x + self.vx * age, self.vy * age - PULL * age * age / 2

    def lasts(self):
        return 2 * self.vy / PULL


def _shade(across, share):
    """Lit from the left; the older the water, the more of it is white."""
    if share > 0.86 or across < -0.55:
        return FOAM

    if share > 0.66:
        return PEWTER[3] if across < 0.3 else PEWTER[2]

    if across < 0.05:
        return SILT[6]

    if across < 0.62:
        return SILT[5]

    return SILT[3]


def _froth(across, share, column, age):
    """White threads with the flood's brown between them, open where the jet thins; None is a gap."""
    thread = (column * 5 + int(age * 0.9)) % 7
    if share > 0.3 and thread in (0, 3) and abs(across) > 0.2:
        return None

    if share > 0.6 or across < -0.3 or thread in (1, 5):
        return FOAM

    if share > 0.4 or across < 0.2:
        return PEWTER[3] if thread % 2 else SILT[6]

    return SILT[6] if across < 0.7 else SILT[5]


def _tone(jet, across, share, column, age):
    return _froth(across, share, column, age) if jet.froths else _shade(across, share)


def _lay(picture, foot, jet, time):
    """One jet, from its white tip down to its foot, so the thick young water lies over the old."""
    oldest = min(time - jet.born, jet.lasts())
    youngest = max(0, time - jet.born - jet.pours)
    if oldest <= youngest:
        return

    spent = youngest / jet.lasts()
    height, width = picture.shape[:2]
    for age in np.arange(oldest, youngest - 0.01, -0.25):
        if spent > 0.12 and (age * 0.55 + jet.x) % 2.2 < 5 * (spent - 0.12):
            continue

        x, up = jet.at(age)
        y = round(foot[1] - 1 - up)
        if up < 0 or not 0 <= y < height:
            continue

        middle = foot[0] + x
        torn = min(1, 0.25 + (age - youngest) / 4) if youngest > 0 else 1
        share = (age - youngest) / (oldest - youngest)
        wide = max(0.5, jet.thick * (1 - 0.72 * share) * (1 - 0.9 * spent) * torn)
        for column in range(round(middle - wide), round(middle + wide) + 1):
            tone = _tone(jet, (column - middle) / wide, share, column, age)
            if tone is not None and 0 <= column < width:
                picture[y, column] = (*tone, 255)


def _loose(picture, foot, jet, time, seed):
    """Drops that ran ahead of the jet."""
    rng = np.random.default_rng(seed)
    for _ in range(4):
        fast, aside, late = rng.uniform(1.04, 1.3), rng.uniform(-0.35, 0.35), rng.uniform(0, 3)
        drop = Jet(jet.x, jet.vx * fast + aside, jet.vy * rng.uniform(0.95, 1.16), 1)
        age = time - jet.born - late
        x, up = drop.at(age)
        column, row = round(foot[0] + x), round(foot[1] - 1 - up)
        if age > 3 and up > 0 and 0 <= column < picture.shape[1] and 1 <= row < picture.shape[0]:
            tall = 2 if abs(drop.vy - PULL * age) > 1.2 else 1
            colour = FOAM if rng.random() < 0.55 else PEWTER[2]
            picture[max(0, row - tall + 1) : row + 1, column] = (*colour, 255)


def skirt(picture, foot, half, seed):
    """Where the water meets the stone: low foam, ragged, thinner outward."""
    for x in range(-half, half + 1):
        column = foot[0] + x
        chance = (x * 37 + seed * 11) % 7
        share = 1 - abs(x) / (half + 1)
        if 0 <= column < picture.shape[1] and (share > 0.55 or chance > 5 - 5 * share):
            tall = 1 + int(share > 0.3 and chance % 2) + int(share > 0.65 and chance % 3 == 0)
            picture[foot[1] - tall : foot[1], column] = (*(FOAM if chance % 3 else PEWTER[2]), 255)

    return picture


def thrown(cell, foot, jets, times, halves):
    out = []
    for frame, time in enumerate(times):
        picture = np.zeros((cell[1], cell[0], 4), np.uint8)
        for i, jet in enumerate(jets):
            _loose(picture, foot, jet, time, 40 + i)
        for jet in jets:
            _lay(picture, foot, jet, time)
        out.append(skirt(picture, foot, halves[frame], frame))

    return out


def crown(wide, tall, count=13):
    """Jets fanned out from a low sheet, tall and short by turns, the outer ones laid first."""
    rng = np.random.default_rng(5)
    jets = []
    for i in range(count):
        side = 2 * i / (count - 1) - 1
        reach = tall * (1 - 0.45 * abs(side) ** 1.4) * (1 if i % 2 else 0.7) * rng.uniform(0.86, 1.12)
        aside = side * wide * 0.05 * rng.uniform(0.8, 1.25)
        jets.append(Jet(side * wide * 0.42, aside, reach, 3.2 - 1.2 * abs(side), rng.uniform(9, 14), rng.uniform(0, 2), True))

    return sorted(jets, key=lambda jet: -abs(jet.x))


def splash(cell, foot):
    times = [3, 7, 11, 15, 19, 23, 28, 33]

    return thrown(cell, foot, crown(32, 3.7), times, [17, 23, 27, 29, 28, 24, 17, 10])


def spout(cell, foot):
    """Up out of the paving and down again: it stands while it pours, then falls apart."""
    sheaf = [
        (-5.4, -0.46, 3.1), (5.2, 0.4, 3.35), (-3.6, -0.2, 3.95), (3.2, 0.26, 3.7),
        (-1.4, -0.1, 4.25), (2.0, 0.12, 4.4), (0.2, 0.0, 4.6),
    ]
    jets = [Jet(x, vx, vy, 2.9, 18 + i % 3, i % 3 * 0.8) for i, (x, vx, vy) in enumerate(sheaf)]
    times = [2, 5, 9, 13, 17, 21, 25, 30, 35, 40]

    return thrown(cell, foot, jets, times, [9, 13, 16, 18, 18, 17, 15, 12, 9, 5])


def boil(cell, foot, frames=6):
    """The warning where a spout will burst: rings run out over the wet paving and bubbles swell."""
    out = []
    for frame in range(frames):
        picture = _wet_patch(cell, foot, frame)
        for ring in range(2):
            _ring(picture, foot, ((frame + ring * frames / 2) % frames) / frames, frame)
        for i, x in enumerate((-9, -4, 1, 5, 10)):
            swell = (frame + i * 3) % frames
            _bubble(picture, foot[0] + x, foot[1] - 4 - (swell > 2) - (i % 2), swell)
        out.append(picture)

    return out


def _wet_patch(cell, foot, frame):
    """The silt that wells up through the joints first, so the rings show on pale stone too."""
    picture = np.zeros((cell[1], cell[0], 4), np.uint8)
    for x in range(-17, 18):
        ragged = (x * 11 + frame * 3) % 5
        high = round(4.2 * np.sqrt(max(0, 1 - (x / 17.5) ** 2)))
        if high > 0 and not (abs(x) > 12 and ragged == 0):
            picture[foot[1] - 5 - high : foot[1] - 4 + high, foot[0] + x] = (*SILT[3 if ragged < 3 else 4], 255)

    return picture


def _ring(picture, foot, grown, frame):
    half, high = 6 + round(12 * grown), 1.2 + 2.4 * grown
    colour = (FOAM, PEWTER[3], PEWTER[2])[min(2, int(grown * 3))]
    for x in range(-half, half + 1):
        rise = high * np.sqrt(max(0, 1 - (x / (half + 0.5)) ** 2))
        for side in (-1, 1):
            if (x * 5 + side * 2 + frame * 3) % 11 > 2:
                picture[round(foot[1] - 5 + side * rise), foot[0] + x] = (*colour, 255)


def _bubble(picture, x, y, swell):
    if swell == 0:
        picture[y - 1 : y, x : x + 2] = (*SILT[6], 255)
    elif swell <= 3:
        size = 2 + (swell > 1)
        picture[y - size : y, x : x + size] = (*SILT[4], 255)
        picture[y - size, x : x + size - 1] = (*FOAM, 255)
        picture[y - size : y - 1, x] = (*FOAM, 255)
    elif swell == 4:
        for dx, dy in ((-2, -4), (3, -4), (0, -6)):
            picture[y + dy, x + dx] = (*FOAM, 255)
