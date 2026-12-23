"""What breaks the long walls under the roofs: a window with half its balusters gone, a blind one, and a pier
that stands out from the wall."""
import numpy as np
from PIL import Image

from bm_art import outlined
from bm_kit_matter import noise
from bm_scene_roofs_courses import SUNLIT
from bm_scene_roofs_under import GOLD, SHADED, TURNED, pillar

LINE = (20, 38, 58)


def balusters(wide=80, tall=32, broken=((2, 9), (3, 0), (4, 5), (7, 12)), every=8):
    """A window's turned balusters with the forest behind them, some snapped off at their foot and one gone
    for good; the low sun is on the left of each."""
    pixels = np.zeros((tall, wide, 4), np.uint8)
    y, x = np.mgrid[0:tall, 0:wide]
    left = dict(broken)
    for number, middle in enumerate(range(every // 2, wide, every)):
        height = left.get(number, tall)
        jag = height - (x + number) % 3 if height < tall else tall
        half = np.array([TURNED[row % len(TURNED)] for row in range(tall)])[:, None] // 2
        post = (np.abs(x - middle) <= half) & (tall - y <= jag)
        pixels[post] = (*SHADED[1].astype(int), 255)
        pixels[post & (x == middle)] = (*SHADED[3].astype(int), 255)
        pixels[post & (x == middle - half)] = (*GOLD, 255)

    sill = y >= tall - 3
    pixels[sill] = (*SHADED[2].astype(int), 255)
    pixels[y == tall - 3] = (*GOLD, 255)

    return Image.fromarray(pixels)


# the blind window's frame and its bars: [middle, first row, past the last one]
FRAME = {'lintel': 6, 'jamb': 4, 'sill': 5}
BARS = ((8, 6, 35), (16, 6, 35), (24, 6, 35), (32, 6, 17), (32, 30, 35), (40, 6, 35))


def blind_window(wide=48, tall=40):
    """One that never let the day in: turned bars carved before a closed wall, in the shade of the roof. The wall
    looks away from the sun, so the light on it is the sky's; one bar has lost its middle."""
    tones = np.zeros((tall, wide), int)
    y, x = np.mgrid[0:tall, 0:wide]
    for middle, first, last in BARS:
        half = np.array([TURNED[row % len(TURNED)] for row in range(tall)])[:, None] // 2
        ragged = np.where((x - middle) % 2 == 0, 1, 0) * (last < tall - FRAME['sill'])
        bar = (np.abs(x - middle) <= half) & (y >= first) & (y < last - ragged)
        tones[bar] = 2
        tones[bar & (x <= middle)] = 3
        tones[bar & (x == middle - half)] = 4
        tones[bar & (y < first + 3) & (first == FRAME['lintel'])] = 1

    for frame, light in ((y < FRAME['lintel'], y == FRAME['lintel'] - 1), (x < FRAME['jamb'], x == 0),
                         (x >= wide - FRAME['jamb'], x == wide - FRAME['jamb']), (y >= tall - FRAME['sill'], y == tall - FRAME['sill'])):
        tones[frame] = 2
        tones[frame & light] = 4

    tones[(y == 0) | ((y > tall - 3) & (x % 24 == 17)) | ((y < FRAME['lintel']) & (x == 29))] = 0
    worn = noise((64, 64), (7, 5), 19)[:tall, :wide]
    tones[(worn > 0.16) & (tones == 2)] = 1
    tones[(worn < -0.12) & (tones == 4)] = 3

    return Image.fromarray(np.dstack([SHADED[tones], np.full((tall, wide), 255)]).astype(np.uint8))


def pier(tall=70):
    """A square pillar set against the wall, from under the ridge's lowest course to the ground: the sun on its
    head and down its left, the wall's own blue below."""
    shaft = np.asarray(pillar(tall - 4, 9)).copy()
    wide = shaft.shape[1] + 6
    out = np.zeros((tall, wide, 4), np.uint8)
    out[4:, 3:-3] = shaft
    out[:4] = (*SHADED[4].astype(int), 255)
    out[0] = (*SUNLIT[3].astype(int), 255)
    out[3] = (*SHADED[0].astype(int), 255)
    head = out[:15]
    there = head[..., 3] > 0
    light = head[..., :3].astype(float) @ [0.3, 0.59, 0.11]
    head[there, :3] = SUNLIT[np.clip((light / 58).astype(int), 0, 3)][there]

    return outlined(Image.fromarray(out), LINE)
