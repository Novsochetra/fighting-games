"""The drowned plank cover as it gives: the flood turning over it while its boards still hold, and the lips
of the hole once they do not. Both lie on the flood, their middle over the shaft's."""
import numpy as np

from pd_fx_tools import wavy
from pd_hill_kit import picture_of

FOAM = (236, 240, 232)
SILT = [(112, 94, 68), (150, 132, 100), (196, 186, 158)]

# the hole in the drowned yard, `(columns either side of its middle, row of the flood's line)`
LIP_HALF, LINE = 58, 4


def hole_lips():
    """`cut-hole-lips`: the flood breaking into the shaft from both sides: its line bent down over each
    edge, a silt-brown film with torn white on it, and between them the dark the water used to cover."""
    rng = np.random.default_rng(17)
    out = np.zeros((26, LIP_HALF * 2, 4))
    white = wavy((26, LIP_HALF * 2), 5, 3, 19)
    crumbled = np.round(wavy((8, LIP_HALF * 2), 9, 8, 21)[0] * 1.6).astype(int)
    for x in range(LIP_HALF * 2):
        side = x + 0.5 - LIP_HALF
        away = LIP_HALF - abs(side) - (3 if side > 0 else 0)
        bend = LINE + round(max(0, away - 5) ** 1.6 * 0.13)
        if away > 6:
            out[max(LINE + crumbled[x], LINE - 1):min(max(bend, LINE + 1), 10), x] = (36, 17, 17, 255)
        if 0 < away < (27 if side < 0 else 21):
            thick = 2 + round(away * 0.16) + int(rng.integers(0, 2))
            for down in range(thick):
                foam = white[min(bend + down, 25), x] > (0.15 if down else -0.5)
                tone = FOAM if foam else SILT[1] if down < 3 else SILT[0]
                if bend + down < 26:
                    out[bend + down, x] = (*tone, 255 if down < 3 else 190)

    return picture_of(out)


WHIRL = (108, 20)
# rings of the turning water: half their width, half their height, how much of each shows
RINGS = [(50, 7.5, 0.42), (39, 6, 0.5), (28, 4.4, 0.58), (17, 2.8, 0.7), (8, 1.4, 0.85)]


def whirl(frame):
    """`cut-whirl`: the water going round and down through the boards, seen almost along its surface: broken
    rings, the inner quicker than the outer, a dark throat in the middle."""
    wide, tall = WHIRL
    out = np.zeros((tall, wide, 4))
    rows, columns = np.mgrid[0:tall, 0:wide]
    throat = np.hypot((columns + 0.5 - wide / 2) / 7, (rows + 0.5 - tall / 2) / 1.8) < 1
    out[throat] = (46, 32, 24, 255)
    for i, (across, down, shown) in enumerate(RINGS):
        gaps = wavy((8, 96), 9 - i, 8, 70 + i)[0]
        for step in range(across * 7):
            angle = step / (across * 7) * 2 * np.pi
            place = int(angle / (2 * np.pi) * 96 - frame / 4 * 96 * (1 if i > 2 else 0.5) * (1 + (i == 4))) % 96
            if gaps[place] < 0.9 - shown * 1.4:
                continue
            x, y = wide / 2 + np.cos(angle) * across, tall / 2 + np.sin(angle) * down
            tone = FOAM if np.sin(angle) < 0.2 and i > 1 else SILT[2] if i > 0 else SILT[1]
            out[int(y), int(x)] = (*tone, 150 + 25 * i)

    return picture_of(out)


def hole_parts():
    return {'cut-hole-lips': hole_lips(), **{f'cut-whirl-{frame}': whirl(frame) for frame in range(4)}}
