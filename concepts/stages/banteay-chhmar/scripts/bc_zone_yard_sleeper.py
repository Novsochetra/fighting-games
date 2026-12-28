"""A tiny story in the niche under the lane: it got dark, so somebody slung his hammock and went to sleep, a
hat over his face and one foot out. He breathes; now and then the foot moves."""
import numpy as np

from bc_kit_shade_matter import ramp
from bc_zone_yard_tools import CANE, ROPE, STALK, finished, piece, ringed, rope, tones_of

SIZE = (58, 19)
SKIN = ramp('#2c2a2c', '#5a3c30', '#8a5c40', '#b3805a', '#cfa078')
STRIPES = ramp('#22333c', '#6a3a30', '#9c5238', '#c4724a', '#e0a070', '#f0c898')


def cloth(breath):
    """The hammock's sling with a man's weight in it, a stripe along its hem."""
    wide, tall = SIZE
    x = np.arange(wide) + 0.5
    share = np.clip((x - 9) / (wide - 18), 0, 1)
    foot = 4 + 4 * share * (1 - share) * 14
    body = 3 + 4.6 * np.sin(np.pi * share) ** 0.7 + breath * (np.abs(share - 0.42) < 0.17)
    y = np.arange(tall)[:, None] + 0.5
    inside = (y <= foot[None]) & (y > foot[None] - body[None]) & (share > 0) & (share < 1)
    down = foot[None] - y
    tones = np.where(down < 1, 1.6, np.where(body[None] - down < 1.2, 4.6, 3.2 - down * 0.1 + ((x // 7) % 2) * 0.4))

    return np.where(inside, tones, np.nan), np.where(inside & (down > 2) & (down < 4), 3 - (x % 6 < 1), np.nan)


def sleeper(breath, toe):
    wide, tall = SIZE
    lines = tones_of(wide, tall)
    rope(lines, [(0, 0), (10, 5)])
    rope(lines, [(wide - 2, 0), (wide - 11, 5)])
    sling, stripe = cloth(breath)

    hat = tones_of(wide, tall)
    for row, left, right in ((3, 17, 20), (4, 15, 22), (5, 13, 25), (6, 12, 26)):
        hat[row + 1, left:right] = np.linspace(4.4, 2.2, right - left)

    foot = tones_of(wide, tall)
    foot[10 - toe:16 - toe, 40:42] = [3.6, 2.6]
    foot[15 - toe:17 - toe, 38:42] = [[3.8, 3.4, 3.0, 2.4], [2.6, 2.4, 2.2, 1.6]]

    return piece((ringed(lines), ROPE), (ringed(sling), STRIPES), (stripe, CANE), (ringed(foot), SKIN), (ringed(hat), STALK))


def pieces():
    return {'yd-sleeper': {'frames': finished([sleeper(0, 0), sleeper(0.9, 0), sleeper(0, 1)])}}
