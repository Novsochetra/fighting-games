"""What the Cave's two falls throw up where they land: low blobs of foam that come and go, a breath of mist, rings."""
import numpy as np

from pd_fx_tools import looped, picture
from pd_hill_kit import picture_of
from pd_kit_matter import noise
from pd_zone_cave_water import CLEAR

FRAMES = 4
# each blob of a foam: how far off the middle (a share of its half), half its width, how tall, its place in the beat
SMALL = ((34, 11), [(-0.6, 4.2, 1.6, 0.3), (-0.08, 5.0, 3.0, 0.0), (0.38, 4.0, 2.2, 0.55), (0.76, 2.6, 1.2, 0.8)])
LARGE = ((76, 24), [(-0.72, 4.6, 1.6, 0.62), (-0.38, 6.0, 2.8, 0.1), (-0.06, 5.4, 3.8, 0.75), (0.24, 5.6, 3.2, 0.4), (0.56, 5.0, 2.2, 0.9), (0.85, 3.0, 1.2, 0.25)])


def foam(kind, frame):
    """Low heads of white water that swell and sink in turn, dark water between them, flecks thrown over them
    and a thin mist."""
    (width, height), blobs = kind
    pixels = haze((width, height), frame)
    half = width / 2
    for off, wide, tall, beat in blobs:
        turn = (beat + frame / FRAMES) % 1
        swell = np.sin(np.pi * turn)
        middle = half + off * half * 0.86 * (0.9 + 0.12 * turn)
        dome(pixels, middle, wide * (0.75 + 0.3 * turn), 1 + tall * swell)
        if turn < 0.5:
            row = int(height - 3 - tall * swell - 3 * turn * 2)
            pixels[max(row, 0), int(middle + (off > 0) * 2 - 1)] = (*CLEAR[4], 230)

    return picture_of(pixels)


def dome(pixels, middle, wide, tall):
    """One head on the last row: white along its top only, grey water showing through under it."""
    height, width = pixels.shape[:2]
    holes = noise((width, height), (4, 2), 509 + int(middle))
    for column in range(max(int(middle - wide), 0), min(int(middle + wide) + 1, width)):
        across = (column + 0.5 - middle) / wide
        rise = int(round(tall * max(0, 1 - across ** 2) ** 0.6))
        for up in range(rise):
            crest = up >= rise - 1
            if crest or holes[height - 1 - up, column] < 0.35:
                pixels[height - 1 - up, column] = (*CLEAR[4 if crest and across < 0.45 else 3 if up >= rise - 2 else 2], 240 if crest else 190)


def haze(size, frame):
    """A few rows of mist over the foam, thin and never still."""
    width, height = size
    wave = looped((height, width), 9, 4, 507, frame, FRAMES)
    y, x = np.mgrid[0:height, 0:width]
    away = np.hypot((x - width / 2) / (width / 2), (height - 1 - y) / (height * 0.95))
    share = np.clip(1 - away, 0, 1) * np.clip(0.7 + wave * 0.5, 0, 1)

    return np.dstack([np.broadcast_to(CLEAR[3], (height, width, 3)), np.floor(share * 5) / 5 * 118]).astype(float)


RINGS = 6


def ring(frame):
    """Two rings that run out over the water from the fall's foot, thin and broken, fainter as they go."""
    width, height = 104, 12
    y, x = np.mgrid[0:height, 0:width]
    share = np.zeros((height, width))
    for lag in (0, 0.5):
        out = (frame / RINGS + lag) % 1
        reach = 15 + out * 34
        far = np.hypot((x - width / 2 + 0.5) / reach, (y - 1) / (reach * 0.18))
        line = (np.abs(far - 1) < 1.1 / (reach * 0.18) * 0.42) & (np.abs(x - width / 2 + 0.5) < reach * 0.94)
        broken = noise((width, height), (7, 3), 511 + int(lag * 10)) > -0.1
        share = np.maximum(share, line * broken * (1 - out) ** 0.7)

    return picture(np.dstack([np.array([150, 168, 168]) * share[..., None], np.where(share > 0, 255, 0)]))
