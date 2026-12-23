"""Smoke, laid on as it is and never added, in a few flat steps of cover: the camp fire's, in puffs that
roll up over each other; the breath of a lamp as it goes out; and the dust that trickles out of a joint
overhead."""
import numpy as np

from bm_fx_dust import DUSTS
from bm_fx_puffs import laid, puffed, stepped
from bm_fx_tools import painted, rough
from bm_inks import BARK, OLD_TIMBER, SKY, TARP

SMOKE, BREATH = (40, 88), (33, 38)
# dark side, body, lit side, from the fire up: warm from its light, then dust-brown, grey, and at last nearly
# the sky's own colour
AT_HEIGHT = np.array([
    TARP[[3, 4, 5]], BARK[[2, 3, 4]], OLD_TIMBER[[2, 3, 4]], OLD_TIMBER[[3, 4, 5]] * 0.6 + SKY['moat'][[1, 2, 3]] * 0.4,
])
TURNS_AT = (5, 22, 44, 70)
# dark side, body, lit side of smoke in the dark
IN_THE_DARK = np.vstack([OLD_TIMBER[3], OLD_TIMBER[4], OLD_TIMBER[6]])
PUFFS, ROLL = 24, 4
# the puffs of a lamp's last breath from its top down: (aside, how far below the top, how big)
PLUME = ((0.5, 0, 0.45), (0.1, 0.6, 0.72), (-0.45, 1.35, 0.82), (0.35, 2.2, 0.74), (-0.3, 3.1, 0.56), (0.1, 3.9, 0.4))
SOFT = (0, 56, 100, 142, 172)


def spine(high, turn):
    """Where the middle of the smoke is, so high over the fire."""
    share = high / SMOKE[1]

    return 8 + 14 * share ** 1.6 + 3.4 * share * np.sin(share * 7 - 2 * np.pi * turn)


def climbing(turn):
    """Every puff of the smoke at one moment, the highest first. They swell as they climb and lie so close
    that no neck shows; one in `ROLL` is the great one, to the right and then to the left of the thread. A
    loop carries each to the place of the one `2 * ROLL` ahead."""
    for i in reversed(range(-2 * ROLL, PUFFS + 1)):
        share = (i + 2 * ROLL * turn) / PUFFS
        if not 0 <= share <= 1:
            continue

        high = 1.5 + (SMOKE[1] - 13) * share ** 1.4
        beat = np.cos(np.pi * i / ROLL)
        radius = (1.3 + 6.6 * share ** 1.05) * (0.92 + 0.34 * abs(beat) * min(1, 3 * share))
        yield spine(high, turn) + 0.5 * radius * beat * min(1, 2.5 * share), SMOKE[1] - high, radius, 1.0


def wearing(air, turn):
    """The higher it is the more of it is torn away, from its right first, where the air draws it."""
    width, height = SMOKE
    up = 1 - np.arange(height)[:, None] / height
    torn = rough(width, 2 * height, (9, 6), 4)
    carried = np.roll(torn, -round(turn * 2 * height), axis=0)[:height]
    lee = (np.arange(width)[None] - spine(height * up, turn)) / 10

    return np.clip(air * (0.94 - 0.34 * up) - np.clip(up - 0.2, 0, 1) ** 1.2 * np.clip(0.42 + 0.85 * carried + 0.55 * lee, 0, 1.6), 0, 1)


def tints(high):
    """The three colours of each pixel of the smoke for its height, in small steps whose seams are uneven."""
    steps = np.linspace(0, len(AT_HEIGHT) - 1, 13)
    ramps = np.array([[np.interp(steps, range(len(AT_HEIGHT)), AT_HEIGHT[:, side, part]) for part in range(3)] for side in range(3)])
    uneven = high + 5 * rough(*SMOKE, (9, 6), 21)
    place = np.interp(uneven, TURNS_AT, np.linspace(0, 12, len(TURNS_AT))).round().astype(int)

    return np.moveaxis(ramps, 1, 2)[:, place]


def smoke(count=8):
    """Off the camp fire: a warm thread at its foot that swells into rolling puffs and wears away."""
    high = SMOKE[1] - np.arange(SMOKE[1])[:, None]
    colours, lumps = tints(high), 0.14 * rough(*SMOKE, (6, 5), 9)
    frames = []
    for i in range(count):
        air, facing = puffed(SMOKE, climbing(i / count), lumps)
        # the whole of it is round as well as each puff, or it would look like beads on a string
        away = (np.arange(SMOKE[0])[None] - spine(high, i / count)) / (2 + 6 * high / SMOKE[1])
        facing = 0.68 * facing - 0.34 * away
        side = np.where(facing > 0.2, 2, np.where(facing < -0.28, 0, 1))
        shown = np.take_along_axis(colours, side[None, ..., None], axis=0)[0]
        frames.append(laid(stepped(wearing(air, i / count), SOFT), shown, SOFT))

    return frames


def exhaled(share):
    """One moment of a lamp's last breath: a wavering thread off the wick whose head swells into a small
    plume. It lets go of the wick half way and wears thin."""
    width, height = BREATH
    head, foot = 5 + 26 * share ** 0.75, 24 * max(0, share - 0.4) ** 1.2
    for up in np.linspace(foot, head, 34):
        part = (up - foot) / (head - foot)
        middle = width // 2 + 4.5 * (up / height) ** 1.6 + 2.6 * (up / height) ** 0.6 * np.sin(up * 0.3 - share * 4)
        yield middle, height - 1 - up, 0.55 + 0.35 * share + 0.8 * part, 0.95 - 0.35 * share

    # a plume of puffs, thin at its top and drawn out again into the thread below
    great = 0.9 + 3.1 * share ** 0.8
    for aside, below, size in PLUME:
        dense = min(1, 3 * share + 0.3) - 0.1 * below * share
        yield middle + aside * great, height - 1 - head + below * great, size * great, dense


def breath(count=7):
    """What a lamp gives as it goes out, once."""
    lumps = rough(*BREATH, (5, 4), 13)
    frames = []
    for share in (np.arange(count) + 0.5) / count:
        air, facing = puffed(BREATH, exhaled(share), 0.12 * lumps)
        air = np.clip(air * (1 - 0.35 * share) - 0.6 * share ** 2.2 * np.clip(0.45 + 0.9 * lumps, 0, 1.4), 0, 1)
        side = np.where(facing > 0.25, 2, np.where(facing < -0.25, 0, 1))
        frames.append(laid(stepped(air, SOFT), IN_THE_DARK[side], SOFT))

    return frames


def trickle(count=4):
    """Dust running out of a joint overhead: a thin broken thread that widens as it falls."""
    frames = []
    for i in range(count):
        tones = np.full((56, 11), np.nan)
        for puff in range(34):
            row = (puff * 23 + i * 56 // count) % 56
            spread = (row / 56) ** 0.8 * 3.4
            tones[row, round(5 + spread * np.sin(puff * 2.7))] = 2 - (puff % 3) * 0.6 - row / 50
            if puff % 4 == 0 and row + 1 < 40:
                tones[row + 1, round(5 + spread * np.sin(puff * 2.7))] = 1

        frames.append(tones)

    return frames


def pictures():
    runs = {f'trickle{name}': [painted(tones, ramp) for tones in trickle()] for name, ramp in DUSTS.items()}

    return {'smoke': smoke(), 'smoke-out': breath(), **runs}
