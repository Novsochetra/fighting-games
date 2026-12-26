"""What lies on the water under the Laterite Cut's benches: the raiders' bamboo raft seen from its side,
one cane thick over the water with its lashings on it, and the painted turtle that has found a log. Four beats
each, over the same broken line of water."""
import numpy as np

from pd_hill_kit import picture_of
from pd_painted_beasts import turtle
from pd_zone_cut_wood import DARK, ROPE

CANE = [(70, 50, 34), (128, 98, 58), (176, 144, 88), (212, 184, 122), (238, 220, 164)]
RING = (206, 206, 190)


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


def on_water(picture, frame):
    pixels = np.asarray(picture).astype(float).copy()
    pixels[18:] = 0

    return picture_of(ringed(pixels, 18, frame, 9))


def afloat():
    return {f'cut-raft-{frame}': raft(frame) for frame in range(4)} | {
        f'cut-turtle-{frame}': on_water(picture, frame) for frame, picture in enumerate(turtle())}
