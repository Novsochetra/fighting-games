"""Dust, laid on as it is and never added: the low skirt a landing knocks out of a floor. It bursts out
both ways along the floor in round puffs, big near the feet and small at both ends, throws up a few
grains, opens in its middle and lifts, then tears and thins away.
"""
import numpy as np

from bm_fx_puffs import laid, puffed, stepped
from bm_fx_tools import rough
from bm_inks import EARTH, ODD_STONE, OLD_TIMBER, STONE, TARP

COVERS = (0, 86, 152, 214)
# its shaded foot, the side away from the light, its body, its back in the light
DUSTS = {
    '': np.vstack([OLD_TIMBER[2] * 0.5 + EARTH[3] * 0.5, OLD_TIMBER[3] * 0.4 + EARTH[4] * 0.6, TARP[4], TARP[5]]),
    '-cool': np.vstack([STONE['pass'][2], STONE['pass'][4], ODD_STONE['pass'][5], ODD_STONE['pass'][6]]),
}
SIZE = (68, 22)
# each puff, the far ones first: (how far out along the floor it gets, how big, how high it lifts, how late
# it comes)
PUFFS = ((-9, 5.9, 7, 0), (10, 6.5, 8, 0), (-3, 3.8, 3, 0), (4, 3.4, 2.4, 0), (-15.5, 4.3, 4.6, 0.02), (17.5, 4.9, 5.4, 0.02),
         (-21, 3.1, 2.6, 0.06), (23.5, 3.5, 3, 0.05), (-26, 2.1, 1.2, 0.12), (29, 2.4, 1.5, 0.1))
# frame by frame: how far along its life, how dense it all is, how much of it is torn out
MOMENTS = (
    (0.1, 0.92, 0.1), (0.25, 0.96, 0.1), (0.42, 0.96, 0.18), (0.58, 0.92, 0.36), (0.73, 0.82, 0.6), (0.87, 0.7, 0.84), (1.0, 0.56, 1.0),
)
# what flies up out of it at first: (which way across, how high)
THROWN = ((-13, 7), (9, 17), (-6, 15), (22, 5), (3, 10), (-19, 10), (16, 8))


def puffs_at(share, scale, size):
    """Where every puff is by now: out fast and slower and slower, and off the floor as it swells."""
    width, height = size
    for i, (reach, big, lifts, late) in enumerate(PUFFS):
        time = np.clip((share - late) / (1 - late), 0, 1)
        out = 1 - (1 - time) ** 2.6
        radius = big * (0.42 + 0.68 * out) * (1 - 0.2 * time ** 3) * scale
        across = width / 2 + (reach * (0.3 + 0.72 * out) + 2.4 * time ** 2) * scale
        down = height - radius * (0.5 + 0.24 * (i % 3)) - lifts * time ** 1.4 * scale
        yield across, down, radius, float(time > 0)


def torn(air, holes, share, tears):
    """Holes that open and lean as it blows, its foot first, for it has lifted; and nothing at the ends."""
    height, width = air.shape
    leaning = np.array([np.roll(row, height - i) for i, row in enumerate(holes)])
    low = np.arange(height)[:, None] / height
    aside = np.abs(np.arange(width) + 0.5 - width / 2) / (width / 2)
    ends = np.clip((1 - aside) * 9 - 0.6, 0, 1)

    return np.clip(air - tears * np.clip(leaning + 0.12 + 0.5 * low * share, 0, 1) * 1.15, 0, 1) * ends


def feathered(step, foot, high):
    """Its foot is no line: here and there it is off the floor, and thinner all along it."""
    step = np.where((high < 0.6 + 1.5 * foot) & (foot > 0.05), 0, step)

    return np.where((high < 2.5) & (step > 1), step - 1, step)


def grains(step, tone, random, share):
    """Loose grains: some that lie out beyond both ends, some thrown up, higher and then lower again."""
    height, width = step.shape
    columns = np.nonzero((step > 0).any(0))[0]
    if len(columns) and share < 0.8:
        for side, end in ((-1, columns[0]), (1, columns[-1])):
            for far in random.exponential(3, 5):
                column = min(max(round(end + side * (1 + far)), 1), width - 2)
                step[height - 1 - int(random.integers(0, 3)), column], tone[height - 1, column] = 2, 1

    thrown = THROWN if height > 16 else THROWN[1:4]
    for across, up in thrown if share < 0.6 else ():
        flown = share / 0.6
        row = round(height - 2 - up * height / 22 * 4 * flown * (1 - flown) * 1.05)
        column = round(width / 2 + across * width / 68 * (0.35 + flown))
        step[max(row, 0), column], tone[max(row, 0), column] = 3, 2

    return step, tone


def skirt(scale, ramp, seed=4):
    size = width, height = round(SIZE[0] * scale), round(SIZE[1] * scale)
    random = np.random.default_rng(seed)
    holes = rough(width, height, (10 * scale ** 0.5, 3.6 * scale ** 0.5), seed) + 0.4 * rough(width, height, (4, 2), seed + 1)
    lumps, foot = 0.12 * rough(width, height, (5, 4), seed + 2), rough(width, 1, (5, 1), seed + 7)
    high = height - 1 - np.arange(height)[:, None]
    frames = []
    for share, dense, tears in MOMENTS:
        air, facing = puffed(size, puffs_at(share, scale, size), lumps)
        step = feathered(stepped(torn(air * dense, holes, share, tears), COVERS), foot, high)
        tone = np.where(facing > 0.36, 3, np.where(facing < -0.28, 1, 2))
        tone = np.where((high < 2.2 * scale + 0.6) & (facing < 0.1 + 0.4 * foot), 0, tone)
        step, tone = grains(step, tone, random, share)
        frames.append(laid(step, ramp[tone], COVERS))

    return frames


def pictures():
    out = {}
    for name, ramp in DUSTS.items():
        out[f'dust{name}'] = skirt(1, ramp)
        out[f'dust-small{name}'] = skirt(0.56, ramp)

    return out
