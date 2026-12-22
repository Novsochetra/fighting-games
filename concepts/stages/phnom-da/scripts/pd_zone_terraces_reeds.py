"""Reeds in the flood by the tunnel's ledge, among which the divers breathe: three clumps, no two alike. One tall
and in seed, one low, one that the current has bent; each blade goes into the water on its own row."""
import numpy as np
from PIL import Image

from pd_kit_matter import ramp

FRAMES = 4
GREEN = ramp('#1e2a1c', '#2f4128', '#4a5e34', '#6e7a44', '#8f9452')
SEED = ramp('#4c3a22', '#7a5e34', '#a5844c')
RING = (206, 212, 196)
# of each clump its size, and its blades: [foot, how long, lean at the tip, whether it is in seed]
CLUMPS = {
    'tall': ((30, 27), ((4, 11, -4, 0), (7, 18, -3, 1), (10, 23, -1, 0), (12, 15, 1, 0), (14, 25, 2, 1), (17, 20, 4, 0), (19, 13, 5, 0), (23, 8, 4, 0))),
    'low': ((19, 15), ((3, 7, -2, 0), (6, 12, -1, 0), (8, 9, 1, 0), (11, 10, 3, 0), (14, 5, 3, 0))),
    'bent': ((31, 18), ((3, 10, 6, 0), (6, 15, 9, 0), (9, 13, 10, 1), (12, 8, 7, 0), (18, 9, 8, 0))),
}
FOOT = 3


def clump(name, frame):
    (wide, tall), blades = CLUMPS[name]
    pixels = np.zeros((tall, wide, 4), np.uint8)
    for i, (foot, long, lean, seeded) in enumerate(blades):
        sway = (0, 1, 1, 0)[(frame + i) % FRAMES] * (1 if lean >= 0 else -1)
        root = tall - FOOT + (0, 2, 1, 0, 2, 1)[i % 6]
        blade(pixels, (foot, root), (long, lean + sway), (2 if i % 2 else 3, seeded))
        if i % 3 == frame % 3:
            pixels[root + (root < tall - 1), max(foot - 1, 0)] = (*RING, 255)

    return Image.fromarray(pixels)


def blade(pixels, start, reach, look):
    """It curves the more the higher it is, two pixels thick at its foot, pale at its tip or in seed there."""
    (foot, root), (long, lean), (tone, seeded) = start, reach, look
    along = [foot + int(round(lean * (up / long) ** 1.7)) for up in range(long + 1)]
    for up, x in ((up, x) for up in range(long) for x in range(along[up], max(along[up], along[up + 1] - 1) + 1)):
        share, row = up / long, root - up
        if not (0 <= x < pixels.shape[1] - 1 and row >= 0):
            continue
        shade = 0 if up < 2 else 1 if share < 0.35 else tone + (share > 0.85)
        pixels[row, x] = (*GREEN[min(shade, 4)].astype(int), 255)
        if share < 0.4:
            pixels[row, x + 1] = (*GREEN[0 if up < 2 else 1].astype(int), 255)
        if seeded and share > 0.74:
            pixels[row, x], pixels[row, x + 1] = (*SEED[2].astype(int), 255), (*SEED[1 if up % 2 else 0].astype(int), 255)


def reeds():
    return {f'reeds-{name}-{frame}': clump(name, frame) for name in CLUMPS for frame in range(FRAMES)}
