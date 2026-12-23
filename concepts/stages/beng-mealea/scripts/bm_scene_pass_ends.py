"""Where a wall of the second plane has come down: its courses end one by one, each on a stone of its own, and
the day beyond falls on the thickness of the wall, so the end is a wall seen from its side and not a cut."""
import numpy as np

TALLS = 8, 15
# how far a course may stand back from the wall's line, and how much further the next one may go
REACH, STEP = 24, 8
# its end from the outside in: the arris the day meets, the wall's own thickness, then the dark joint behind it
FACE = (4.9, 4.3, 3.9, 3.7, 0.4)
LIP, UNDER = 5.2, 0.5


def courses(tall, random):
    rows = [-int(random.integers(0, 6))]
    while rows[-1] < tall:
        rows.append(rows[-1] + int(random.integers(*TALLS)))

    return list(zip(rows, rows[1:]))


def stood_back(rows, random):
    """How far each course stands back: it wanders, and never twice the same."""
    out = [int(random.integers(4, REACH - 4))]
    for _ in rows[1:]:
        aside = int(random.integers(3, STEP + 1)) * random.choice((-1, 1))
        there = out[-1] + aside
        out.append(there if 0 <= there <= REACH else out[-1] - aside)

    return out


def broken_end(tones, seed):
    """The tones of a wall with its right end broken; what is gone is not a number."""
    random = np.random.default_rng(seed)
    tall, wide = tones.shape
    rows = courses(tall, random)
    for (top, foot), back in zip(rows, stood_back(rows, random)):
        band = slice(max(top, 0), min(foot, tall))
        end = wide - back
        tones[band, end:] = np.nan
        for step, tone in enumerate(FACE):
            tones[band, end - 1 - step] = tone

        bite = int(random.integers(1, 4))
        for row in range(bite):
            tones[band][row:row + 1, end - bite + row:end] = np.nan

    return edged(tones, wide - REACH - len(FACE))


def edged(tones, first):
    """The light on every open top, the dark under every open foot."""
    part = tones[:, first:]
    solid = ~np.isnan(part)
    above, below = np.roll(solid, 1, 0), np.roll(solid, -1, 0)
    above[0], below[-1] = True, True
    part[solid & ~above] = LIP
    part[solid & ~below] = UNDER

    return tones
