"""What lies on the water under the Laterite Cut's benches: the raiders' bamboo raft seen from its side,
one cane thick over the water with its lashings on it, and a pond turtle that has found a log. Four beats each,
over the same broken line of water."""
import numpy as np

from pd_hill_kit import picture_of
from pd_zone_cut_wood import DARK, ROPE

CANE = [(70, 50, 34), (128, 98, 58), (176, 144, 88), (212, 184, 122), (238, 220, 164)]
RING = (206, 206, 190)
SHELL = {'k': (26, 26, 22), 'd': (54, 52, 34), 'm': (86, 84, 48), 'l': (124, 120, 66), 'p': (164, 158, 96),
         's': (112, 104, 62), 'y': (196, 176, 92), 'u': (150, 128, 74)}
# a pond turtle seen from its side, its neck drawn in or stretched out to look about
BODY = ['....kkkkk.....', '..kkmlplmkk...', '.kmdlmldmlmk..', 'kdmlmdlmdlmdk.', 'kuudduudduuduk', '.kssk...kssk..']
NECKS = {'in': [(13, 3, 'k'), (14, 3, 'k'), (13, 4, 's'), (14, 4, 's'), (15, 4, 'k'), (14, 5, 'k')],
         'out': [(13, 3, 's'), (14, 2, 's'), (15, 1, 's'), (16, 1, 'y'), (17, 1, 'k'), (15, 0, 'k'), (16, 0, 'k'),
                 (15, 2, 'k'), (16, 2, 'k'), (14, 3, 'k'), (13, 4, 'k')]}
LOG = [(34, 24, 20), (62, 46, 34), (92, 72, 50), (128, 106, 76)]


def ringed(pixels, line, frame, seed, reach=2):
    """The water's broken line under what stands on it, sliding a little with each beat."""
    foot = np.flatnonzero(pixels[line - 3:line, :, 3].any(0))
    gaps = np.random.default_rng(seed).random(pixels.shape[1])
    for x in foot:
        for near in range(max(x - reach, 0), min(x + reach + 1, pixels.shape[1])):
            if gaps[(near + frame * 3) % len(gaps)] < 0.62:
                pixels[line, near] = (*RING, 220)

    return pixels


def cane(pixels, left, right, top, seed):
    """One cane, four rows of it over the water, a ring at each of its joints."""
    rng = np.random.default_rng(seed)
    joint = left + int(rng.integers(5, 9))
    for x in range(left, right):
        for row, tone in enumerate((4, 3, 2, 1)):
            pixels[top + row, x] = (*CANE[tone - (x == right - 1)], 255)
        if x == joint:
            pixels[top:top + 4, x, :3] = [CANE[2], CANE[1], CANE[1], CANE[0]]
            pixels[top, x + 1 if x + 1 < right else x, :3] = CANE[4]
            joint += int(rng.integers(8, 13))


def raft(frame):
    """The near cane, the sawn end of the next one past its left end, three lashings with loose ends and
    the pole that held it, laid along the top."""
    out = np.zeros((12, 54, 4))
    dip = frame % 2
    top = 5 + dip
    cane(out, 5, 50, top, 7)
    out[top:top + 4, 1:5] = (*CANE[1], 255)
    out[top + 1:top + 3, 2:4, :3] = DARK
    out[top, 1:5, :3] = CANE[3]
    for x in range(13, 46):
        out[top - 1 - (x > 30), x] = (*CANE[3 if x % 9 else 1], 255)
    for x, loose in ((11, 2), (27, 1), (43, 3)):
        for step in range(3):
            out[top - 2:top + 4, x + step] = (*ROPE[(3, 2, 1)[step]], 255)
        out[top - 2 - loose:top - 2, x + 2] = (*ROPE[2], 255)
    out[9:] = 0

    return picture_of(ringed(out, 9, frame, 5))


def turtle(frame):
    """`cut-turtle`: on a broken log that rides low, it stretches its neck on one beat in four."""
    out = np.zeros((16, 44, 4))
    dip = frame % 2
    for x in range(2, 42):
        end = x in (2, 41)
        for down, tone in enumerate((3, 2, 1, 0)):
            grain = (x * 5 + down * 3) % 11 == 0
            out[9 + dip + down, x] = (*LOG[max(tone - grain - end, 0)], 255)
    out[8 + dip, 33:36] = (*LOG[2], 255)
    out[7 + dip, 35:37] = (*LOG[3], 255)
    for row, line in enumerate(BODY):
        for x, mark in enumerate(line):
            if mark != '.':
                out[3 + dip + row, 10 + x] = (*SHELL[mark], 255)
    for x, row, mark in NECKS['out' if frame == 2 else 'in']:
        out[3 + dip + row, 10 + x] = (*SHELL[mark], 255)
    out[13:] = 0

    return picture_of(ringed(out, 13, frame, 9, 2))


def afloat():
    return {f'{name}-{frame}': draw(frame) for name, draw in (('cut-raft', raft), ('cut-turtle', turtle))
            for frame in range(4)}
