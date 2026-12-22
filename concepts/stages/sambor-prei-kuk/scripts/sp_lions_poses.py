"""Every pose of a standing lion, strip by strip (sp_lions_puppet.py says what the numbers mean)."""
import math

LEGS = ('nearFore', 'farFore', 'nearHind', 'farHind')
# a paw is down for five of the eight frames, going back 7 px in each: at six ticks a frame that is
# 0.58 of a world pixel a tick, the speed at which a walking lion's paws hold the ground
STRIDE, DOWN = 17.5, 0.625
FALLS = {'nearHind': 0.0, 'nearFore': 0.25, 'farHind': 0.5, 'farFore': 0.75}


def paws(near_fore=(0, 0, 0), far_fore=(0, 0, 0), near_hind=(0, 0, 0), far_hind=(0, 0, 0)):
    return dict(zip(LEGS, (near_fore, far_fore, near_hind, far_hind)))


def step(phase, high):
    if phase <= DOWN:
        return math.floor(STRIDE - 2 * STRIDE * phase / DOWN + 0.5), 0, 0

    t = (phase - DOWN) / (1 - DOWN)
    reach = (1 - math.cos(math.pi * t)) / 2

    return round(STRIDE * (2 * reach - 1)), round(high * math.sin(math.pi * t) ** 0.8), 26 - 34 * t


def walk():
    frames = []
    for i in range(8):
        wave = 2 * math.pi * i / 8
        # its weight goes over each foreleg as that leg stands under it
        frames.append({
            'body': (0, round(0.5 - 0.6 * math.cos(2 * wave)), 0.8 * math.sin(2 * wave)),
            'chest': (0, 0, 1.6 * math.sin(2 * wave + 2.2)),
            'head': (0, 0, 2.2 * math.sin(2 * wave + 0.6)),
            'tail': (5 * math.sin(wave), 6 * math.sin(wave - 1)),
            **{leg: step((i / 8 + at) % 1, 8 if 'Fore' in leg else 6) for leg, at in FALLS.items()},
        })

    return frames


IDLE = [
    {'tail': (0, 0)},
    {'body': (0, 1, 0), 'tail': (-2, -3)},
    {'body': (0, 1, 0), 'chest': (0, 0, 0.6), 'head': (0, 1, 0), 'tail': (-3, -6)},
    {'chest': (0, 0, 0.6), 'head': (0, 1, 0), 'tail': (-1, -3)},
]

ATTACK = [
    {'body': (-3, 1, -1), 'head': (0, 1, 2), 'tail': (4, 0), **paws((2, 5, 16))},
    {'body': (-6, 1, -4), 'chest': (0, 0, -3), 'head': (-1, 0, 4), 'jaw': 0.2, 'tail': (8, 5), **paws((8, 20, 34))},
    {'body': (-7, 1, -7), 'chest': (0, 0, -5), 'head': (-2, 0, 6), 'jaw': 0.4, 'tail': (10, 8), **paws((17, 38, 4))},
    {'body': (14, 4, 4), 'chest': (2, 0, 4), 'head': (3, 1, -5), 'jaw': 1, 'tail': (-10, -10), **paws((52, 22, -6), far_fore=(5, 0, 0), near_hind=(0, 0, 10))},
    {'body': (14, 5, 5), 'chest': (2, 0, 4), 'head': (3, 2, -3), 'jaw': 0.9, 'tail': (-12, -14), **paws((47, 10, 3), far_fore=(5, 0, 0), near_hind=(0, 0, 12))},
    {'body': (9, 4, 3), 'chest': (0, 0, 2), 'head': (2, 1, 0), 'jaw': 0.4, 'tail': (-6, -8), **paws((27, 0, 0), far_fore=(5, 0, 0), near_hind=(0, 0, 5))},
    {'body': (4, 2, 1), 'head': (1, 1, 1), 'jaw': 0.1, 'tail': (-2, -2), **paws((14, 6, 14), far_fore=(5, 0, 0))},
    {'body': (0, 1, 0), 'head': (0, 1, 0), **paws((3, 2, 6), (2, 3, 8))},
]

HURT = [
    {'body': (-5, 1, -4), 'chest': (0, 0, -3), 'head': (-4, -1, -9), 'jaw': 0.8, 'eyes': 'shut', 'tail': (12, 14), **paws((-1, 3, -6))},
    {'body': (-6, 2, -3), 'chest': (0, 0, -1), 'head': (-3, 1, -4), 'jaw': 0.9, 'eyes': 'shut', 'tail': (6, 10)},
    {'body': (-4, 2, -1), 'head': (0, 2, 5), 'jaw': 0.4, 'eyes': 'half', 'tail': (-4, 0)},
    {'body': (-1, 1, 0), 'head': (0, 1, 2), 'jaw': 0.1, 'tail': (-2, -4)},
]

DAZED = [
    {'body': (0, 4, 1), 'chest': (0, 1, 2), 'head': (2, 5, 13), 'jaw': 0.35, 'eyes': 'half', 'tail': (-10, -12)},
    {'body': (1, 4, 1), 'chest': (0, 1, 3), 'head': (4, 6, 16), 'jaw': 0.45, 'eyes': 'half', 'tail': (-11, -14)},
    {'body': (0, 5, 1), 'chest': (0, 1, 3), 'head': (2, 6, 14), 'jaw': 0.5, 'eyes': 'shut', 'tail': (-12, -14)},
    {'body': (-1, 4, 1), 'chest': (0, 1, 2), 'head': (0, 5, 11), 'jaw': 0.4, 'eyes': 'half', 'tail': (-11, -12)},
]

BRACED = paws((5, 0, 0), (6, 0, 0), (-4, 0, 0), (-3, 0, 0))
ROAR = [
    {'body': (-2, 1, -1), 'head': (-1, 1, 5), 'tail': (4, 4), **paws((3, 3, 10))},
    {'body': (-5, 2, -5), 'chest': (0, 0, -3), 'head': (-3, 1, 7), 'tail': (8, 8), **BRACED},
    {'body': (-7, 2, -7), 'chest': (0, 0, -5), 'head': (-5, -1, 2), 'jaw': 0.1, 'tail': (12, 12), **BRACED},
    {'body': (3, 2, -2), 'chest': (0, 0, -2), 'head': (4, -1, -9), 'jaw': 1, 'tail': (-8, -10), **BRACED},
    {'body': (5, 3, 0), 'chest': (0, 0, -1), 'head': (7, 0, -13), 'jaw': 1.35, 'tail': (-12, -16), **BRACED},
    {'body': (4, 3, -1), 'chest': (0, 0, -1), 'head': (6, 0, -11), 'jaw': 1.25, 'tail': (-9, -12), **BRACED},
    {'body': (5, 3, 0), 'chest': (0, 0, -1), 'head': (7, 1, -13), 'jaw': 1.4, 'tail': (-12, -16), **BRACED},
    {'body': (4, 3, 0), 'chest': (0, 0, -1), 'head': (5, 0, -9), 'jaw': 1.1, 'tail': (-8, -12), **BRACED},
    {'body': (1, 2, 0), 'head': (2, 1, 1), 'jaw': 0.2, 'tail': (-2, -4), **paws((3, 0, 0), (3, 0, 0), (-2, 0, 0), (-1, 0, 0))},
]

SLAM = [
    {'body': (-2, 5, 1), 'head': (0, 2, 3), 'tail': (-4, 0)},
    {'body': (-5, 9, -1), 'chest': (0, 1, 1), 'head': (-1, 2, 2), 'jaw': 0.1, 'tail': (-8, -6)},
    {'body': (-5, 3, -10), 'chest': (0, 0, -5), 'head': (-2, 0, 5), 'jaw': 0.3, 'tail': (6, 8), **paws((4, 13, 24), (6, 11, 24))},
    {'body': (-4, 0, -18), 'chest': (0, 0, -8), 'head': (-2, 0, 8), 'jaw': 0.6, 'tail': (12, 12), **paws((10, 32, 34), (11, 30, 34))},
    {'body': (-3, 0, -21), 'chest': (0, 0, -9), 'head': (0, 0, 10), 'jaw': 0.9, 'tail': (16, 16), **paws((16, 40, 22), (15, 39, 26))},
    {'body': (6, 9, 7), 'chest': (0, 0, 4), 'head': (3, 2, 2), 'jaw': 1, 'tail': (-14, -16), **paws((10, 0, 0), (9, 0, 0), (0, 0, 10), (0, 0, 8))},
    {'body': (5, 7, 5), 'chest': (0, 0, 3), 'head': (2, 3, 5), 'jaw': 0.6, 'tail': (-8, -14), **paws((10, 0, 0), (9, 0, 0), (0, 0, 4), (0, 0, 3))},
    {'body': (2, 3, 1), 'head': (1, 2, 3), 'jaw': 0.2, 'tail': (-2, -4), **paws((7, 0, 0), (6, 0, 0))},
]

# thrown back through the air and down on its belly: 0 stands, 1 to 4 fly, 5 to 8 land and lie
KO = [
    {},
    {'body': (-4, -6, -14), 'chest': (0, 0, -6), 'head': (-3, 0, -8), 'jaw': 0.9, 'eyes': 'shut', 'tail': (16, 18),
     **paws((8, 24, 30), (12, 20, 26), (6, 3, 22), (10, 5, 18))},
    {'body': (-5, -8, -17), 'chest': (0, 0, -7), 'head': (-4, 0, -4), 'jaw': 1, 'eyes': 'shut', 'tail': (20, 24),
     **paws((13, 34, 26), (17, 30, 20), (9, 8, 26), (14, 11, 22))},
    {'body': (-4, -6, -13), 'chest': (0, 0, -5), 'head': (-3, 1, 3), 'jaw': 0.8, 'eyes': 'shut', 'tail': (12, 20),
     **paws((14, 30, 14), (18, 26, 10), (10, 9, 18), (15, 12, 14))},
    {'body': (-2, -3, -5), 'chest': (0, 0, -2), 'head': (-1, 2, 7), 'jaw': 0.6, 'eyes': 'shut', 'tail': (4, 12),
     **paws((14, 17, 4), (16, 14, 2), (8, 6, 8), (12, 8, 6))},
    {'body': (0, 14, 1), 'chest': (0, 2, 2), 'head': (2, 4, 7), 'jaw': 0.8, 'eyes': 'shut', 'tail': (-12, -10),
     **paws((20, 0, 0), (12, 0, 0), (14, 0, 0), (12, 0, 0))},
    {'body': (0, 17, 1), 'chest': (0, 3, 2), 'head': (4, 8, 13), 'jaw': 0.3, 'eyes': 'shut', 'tail': (-16, -20),
     **paws((24, 0, 0), (14, 0, 0), (18, 0, 0), (14, 0, 0))},
    {'body': (0, 16, 1), 'chest': (0, 3, 2), 'head': (4, 7, 11), 'jaw': 0.3, 'eyes': 'shut', 'tail': (-14, -14),
     **paws((24, 0, 0), (14, 0, 0), (18, 0, 0), (14, 0, 0))},
    {'body': (0, 18, 1), 'chest': (0, 3, 2), 'head': (4, 9, 14), 'jaw': 0.2, 'eyes': 'shut', 'tail': (-16, -18),
     **paws((24, 0, 0), (14, 0, 0), (18, 0, 0), (14, 0, 0))},
]

# the leap: down on its forelegs with its rump up and wagging (0 to 3), the push (4), and after the
# painted leap (sp_lions_leap.py) the forepaws first, the crouch it lands in, and up
POUNCE_IN = [
    {'body': (-1, 3, 1), 'head': (0, 1, 2), 'tail': (4, 0), **paws((3, 0, 0), (3, 0, 0))},
    {'body': (-3, 3, 5), 'chest': (0, 4, 4), 'head': (1, 2, -2), 'jaw': 0.1, 'tail': (8, 10), **paws((7, 0, 0), (7, 0, 0))},
    {'body': (-5, 3, 6), 'chest': (0, 5, 5), 'head': (1, 3, -4), 'jaw': 0.25, 'tail': (16, 18), **paws((7, 0, 0), (7, 0, 0))},
    {'body': (-3, 4, 6), 'chest': (0, 5, 5), 'head': (1, 3, -4), 'jaw': 0.25, 'tail': (4, 0), **paws((7, 0, 0), (7, 0, 0))},
    {'body': (12, -2, -17), 'chest': (3, 0, -6), 'head': (4, 0, 8), 'jaw': 0.7, 'tail': (-6, -12),
     **paws((36, 38, 8), (33, 34, 12), (-7, 0, 14), (-5, 0, 14))},
]
POUNCE_OUT = [
    {'body': (-2, -4, 13), 'chest': (0, 0, 5), 'head': (3, 2, -8), 'jaw': 0.8, 'tail': (14, 20),
     **paws((13, 0, 0), (16, 0, 0), (-16, 21, 34), (-13, 19, 34))},
    {'body': (3, 10, 4), 'chest': (0, 3, 3), 'head': (3, 4, 3), 'jaw': 0.5, 'tail': (-10, -16), **paws((13, 0, 0), (13, 0, 0), (6, 0, 0), (6, 0, 0))},
    {'body': (1, 3, 1), 'head': (1, 2, 2), 'jaw': 0.1, 'tail': (-2, -6), **paws((6, 0, 0), (6, 0, 0), (2, 0, 0), (2, 0, 0))},
]
# off the lintel it comes down harder: paws first, flat on the flags, then low and panting
DIVE_OUT = [
    {**POUNCE_OUT[0], 'body': (-3, -6, 17), 'head': (3, 2, -12)},
    {'body': (3, 14, 3), 'chest': (0, 4, 3), 'head': (4, 6, 5), 'jaw': 0.7, 'tail': (-14, -20), **paws((17, 0, 0), (14, 0, 0), (10, 0, 0), (9, 0, 0))},
    {'body': (2, 10, 2), 'chest': (0, 3, 2), 'head': (3, 5, 6), 'jaw': 0.4, 'tail': (-10, -14), **paws((13, 0, 0), (12, 0, 0), (7, 0, 0), (6, 0, 0))},
]
