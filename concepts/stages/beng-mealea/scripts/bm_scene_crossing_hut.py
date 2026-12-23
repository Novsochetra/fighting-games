"""Whoever lives by the moat: a fisher's hut on stilts, and the smoke of its cooking fire in frames."""
import numpy as np

from bm_inks import ROPE, in_light
from bm_scene_crossing_parts import RAMPS, picture

# a fisher's hut on stilts: r the roof in the sun, s its shade, w its wall, d the dark in it, p a post
HUT = (
    '.........rr...............',
    '......rrrRRrr.............',
    '....rrRRRRRRRrr...........',
    '..rrRRRRRRRRRRRrr.........',
    '.rRRRRRRRRRRRRRRRss.......',
    'rRRsRRRsRRRsRRRsssss......',
    '.ssssssssssssssssss.......',
    '...wwWWddwwWWwwdds........',
    '...wwWWddwwWWwwdds........',
    '...wwWWddwwWWwwdds........',
    '..pppppppppppppppppppp....',
    '...p...p....p...p...p.....',
    '...p...p....p...p...p.....',
    '...p...p....p...p...p.....',
)


def hut_inks():
    straw, stone = in_light(ROPE, 'moat'), RAMPS['stone']

    return dict(r=straw[5], R=straw[4], s=straw[2], w=straw[3], W=straw[4], d=stone[1], p=stone[2])


def hut():
    inks = hut_inks()
    rgb = np.zeros((len(HUT), len(HUT[0]), 3))
    solid = np.zeros(rgb.shape[:2], bool)
    for y, row in enumerate(HUT):
        for x, mark in enumerate(row):
            if mark != '.':
                rgb[y, x], solid[y, x] = inks[mark], True

    return picture(rgb, solid)


def smoke():
    """The cooking fire of whoever lives in the hut: a thread that climbs and leans off the wind."""
    random = np.random.default_rng(6)
    puffs = [(climb, random.uniform(-1.2, 1.2), random.uniform(0.7, 1.3)) for climb in np.linspace(0, 1, 9, endpoint=False)]
    y, x = np.mgrid[0:40, 0:24].astype(float)
    frames = []
    for beat in range(4):
        rgb, solid = np.zeros((40, 24, 3)), np.zeros((40, 24), bool)
        for climb, slip, big in puffs:
            at = climb + beat / 4 / 9
            middle, row, half = 5 + at ** 1.4 * 13 + slip, 38 - at * 35, (1 + at * 2.4) * big
            puff = np.hypot((x - middle) / half, (y - row) / (half * 0.8)) < 1
            # it is torn into threads the higher it is, never sifted
            thin = np.sin(x * 1.1 + y * 0.8 + beat * 1.6) > (at - 0.45) * 2.2
            solid |= puff & thin
            rgb[puff] = (238, 240, 214) if at < 0.5 else (226, 234, 206)

        frames.append(picture(rgb, solid))

    return frames
