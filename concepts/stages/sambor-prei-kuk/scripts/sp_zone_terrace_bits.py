"""Small things of the Lion Terrace that the shared pieces do not fit: a young fig on the gateway's lintel (`te-seedling`),
and dry grass and the gateway itself, their feet clear of the flags' sunlit lip (`te-straw`, `te-gateway`).
"""
import math

import numpy as np
from PIL import Image

from sp_art import GAME
from sp_zone_terrace_growth import along
from sp_zone_terrace_stone import ROOT, STONE, Paint

# a fig's leaf in the sun and one in its own crown's shade: its lit half, its rib, its other half, its edge
SUNLIT = [(226, 214, 128), (244, 234, 170), (174, 176, 92), (112, 126, 70)]
SHADED = [(142, 152, 86), (176, 180, 112), (98, 116, 72), (62, 84, 70)]
# the bent stem from the lintel up, and the twigs off it
STEM = [(12, 23), (12, 20), (10, 17), (9, 14), (11, 10), (12, 7)]
TWIGS = [[(9, 14), (6, 13)], [(10, 17), (14, 15)], [(11, 10), (15, 8)], [(10, 12), (7, 9)]]
# each leaf: (where it hangs from, the way it points in degrees, its length, half its width, whether the sun is on it)
LEAVES = [
    ((14, 15), 28, 8, 2.4, False), ((6, 13), 152, 7, 2.2, False), ((15, 8), -8, 8, 2.5, False),
    ((12, 7), -58, 8, 2.3, True), ((7, 9), -150, 7, 2.3, True), ((11, 7), -112, 6, 1.9, False),
]


def leafed(paint, foot, angle, long, half, tones):
    """one leaf from its stalk out to its drip tip, the half toward the sun the paler"""
    ahead = math.radians(angle)
    across = (-math.sin(ahead), math.cos(ahead))
    # the side that looks up and to the left has the sun
    sunny = 1 if across[0] + across[1] * 1.4 < 0 else -1
    for y in range(-long - 1, long + 2):
        for x in range(-long - 1, long + 2):
            along_it = x * math.cos(ahead) + y * math.sin(ahead)
            aside = x * across[0] + y * across[1]
            share = along_it / long
            if not 0 <= share <= 1:
                continue

            wide = half * (1 if share < 0.42 else max(0, (1 - share) / 0.58)) * min(1, share * 5 + 0.3) + 0.35
            if abs(aside) > wide:
                continue

            tone = 1 if abs(aside) < 0.5 and share < 0.8 else 0 if aside * sunny > 0 else 2
            if aside * sunny < 0 and abs(aside) > wide - 0.9:
                tone = 3

            paint.put(foot[0] + x, foot[1] + y, tones[tone])


def seedling():
    paint = Paint(26, 25)
    for points in TWIGS:
        for x, y in along(points):
            paint.put(x, y, ROOT[2])

    for i, (x, y) in enumerate(along(STEM)):
        paint.put(x, y, ROOT[1])
        if i < 12:
            paint.put(x + 1, y, ROOT[3])

    for foot, angle, long, half, sun in LEAVES:
        leafed(paint, foot, angle, long, half, SUNLIT if sun else SHADED)

    # its first roots over the lintel's edge
    for x, y in [(11, 24), (10, 24), (13, 24), (14, 24), (15, 24)]:
        paint.put(x, y, ROOT[1 if x < 13 else 2])

    return paint.values


def straw():
    """the painted dry grass down to its own foot, without the pool of shade under it"""
    grass = np.asarray(Image.open(GAME / 'backdrops/sambor-prei-kuk/dress/te-grass.png').convert('RGBA')).copy()
    grass[grass[..., 3] < 255] = 0
    paint = Paint(grass.shape[1], grass.shape[0] - 1)
    paint.values[:] = grass[:-1]
    foot = int(np.nonzero(grass[..., 3].any(axis=1))[0].max())
    for start, end in ((9, 12), (15, 17)):
        for x in range(start, end):
            paint.put(x, foot + 1, (24, 46, 58), 120)

    return paint.values


def gateway():
    """the shared gateway, its lintel's top 72 over the flags, ending on the row over them with no pool of shade between
    its posts"""
    whole = np.asarray(Image.open(GAME / 'backdrops/sambor-prei-kuk/dress/gateway.png').convert('RGBA'))[:72].copy()
    whole[whole[..., 3] < 255] = 0
    paint = Paint(whole.shape[1], whole.shape[0])
    paint.values[:] = whole
    for x in range(whole.shape[1]):
        paint.over(x, 71, STONE[9], 0.6)

    return paint.values

