"""What moves in the light of Baray's Edge: the glints of the sun on the water, rings and drips."""
from functools import partial

import numpy as np
from PIL import Image


def glint(frame):
    pixels = np.zeros((3, 9, 4), np.uint8)
    half = [1, 2, 4][frame]
    pixels[1, 4 - half:5 + half] = (226, 206, 158, 255)
    pixels[1, 4] = (244, 226, 178, 255)
    if frame == 2:
        pixels[[0, 2], 4] = (232, 212, 164, 220)

    return Image.fromarray(pixels)


def ripple(frame):
    """Wind on far water: three level strokes, no lighter than the sky they give back."""
    pixels = np.zeros((5, 27, 4), np.uint8)
    for row, half, aside in ((0, 4, 3), (2, 9, 0), (4, 5, -4)):
        half += frame - (row == 2)
        pixels[row, 13 + aside - half:13 + aside + half] = (196, 206, 178, (96, 132, 168)[frame])
        pixels[row, 13 + aside + frame] = 0

    return Image.fromarray(pixels)


def fish_ring(frame):
    """Where a fish has touched the surface: a flat ring opening and thinning."""
    pixels = np.zeros((7, 33, 4), np.uint8)
    reach = 3 + frame * 2.6
    alpha = 250 - frame * 34
    for turn in np.linspace(0, 2 * np.pi, 80):
        x, row = int(round(16 + reach * np.cos(turn))), int(round(3 + reach * 0.18 * np.sin(turn)))
        if frame < 3 or int(turn * 5) % 2:
            pixels[row, x] = (196, 210, 180, alpha)

    if frame < 2:
        pixels[1 - frame:3, 16] = (214, 222, 192, 255)

    return Image.fromarray(pixels)


def drip(frame, drop=40):
    """A drop from an underside: it swells, falls `drop` rows, and rings where it lands."""
    pixels = np.zeros((drop + 3, 15, 4), np.uint8)
    if frame < 2:
        pixels[0:2 + frame, 7] = (220, 244, 232, 255)
    elif frame < 6:
        row = (frame - 2) * (drop - 4) // 3
        pixels[row:row + 4, 7] = (232, 250, 238, 230)
    else:
        reach = 2 + (frame - 6) * 2
        pixels[drop, [7 - reach, 6 - reach + 2, 6 + reach, 7 + reach]] = (232, 250, 238, 255 - (frame - 6) * 90)
        pixels[drop - 2 - (frame - 6), [5, 9]] = (232, 250, 238, 200)

    return Image.fromarray(pixels)


SHINE = [(250, 178, 92), (218, 134, 66), (166, 106, 62)]
# its dashes, thinner and further apart the nearer they lie: (row, (middle, half its length) each)
BROKEN = [(0, [(0, 4)]), (2, [(-3, 2), (3, 2)]), (3, [(1, 2)]), (5, [(-1, 4)]), (7, [(4, 2), (-5, 1)]), (9, [(-2, 2)]),
          (12, [(3, 2)]), (15, [(-4, 1)])]


def shine(frame):
    """A lamp's amber broken into strokes on the water under it."""
    pixels = np.zeros((16, 30, 4), np.uint8)
    for i, (row, spots) in enumerate(BROKEN):
        for middle, half in spots:
            aside = [0, 1, 0, -1][(frame + i * 3 + middle) % 4]
            long = max(half + [0, 1, 0, -1][(frame + i + middle) % 4], 1)
            pixels[row, 15 + middle + aside - long:15 + middle + aside + long] = (*SHINE[i // 3], 245 - i * 24)

    return Image.fromarray(pixels)


FRAMES = {
    **{f'dress/ed-glint-{i}': partial(glint, i) for i in range(3)},
    **{f'dress/ed-ripple-{i}': partial(ripple, i) for i in range(3)},
    **{f'dress/ed-ring-{i}': partial(fish_ring, i) for i in range(6)},
    **{f'dress/ed-drip-{i}': partial(drip, i) for i in range(9)},
    # from the tree's roots, past the foot of the wall and down to the lake before it
    **{f'dress/ed-drip-far-{i}': partial(drip, i, 58) for i in range(9)},
    **{f'dress/ed-shine-{i}': partial(shine, i) for i in range(4)},
}
