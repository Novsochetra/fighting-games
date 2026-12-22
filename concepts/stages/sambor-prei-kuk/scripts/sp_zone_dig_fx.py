"""The Dig's seep pool: water that moves and gives back the light over it.

dig-pool-deep    the pool's own body, tiled along the shallows and drifting slowly right
dig-pool-ripple  pale crests alone, drifting the other way over it, so the two never line up
dig-pool-day     the day shaft given back by the water, broken into crests (added)
dig-pool-lamp    a lamp given back by it, an amber column whole at the surface and thinning out downwards (added)
dig-drain-glint-a, -b   two runs of light on the water in the old drains (added)
dig-pool-shaft   where the day shaft strikes the water: a lit oval with flecks in it (added)
dig-day-heap     where the day from the hole lies on the heap: a soft oval (added)
dig-pool-mirror  what stands over the pool given back dark and broken: trestle legs, the stone, the
                 lantern's amber and the roots (laid once along the pool, drawn over its body)

Run: python3 sp_zone_dig_fx.py  (writes into the game's fx folder)
"""

import os

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(
    HERE, '../../../../apps/web/games/steel-and-dust-2/assets/backdrops/sambor-prei-kuk/fx'
)

DEEP = [(0x1c, 0x3a, 0x40), (0x16, 0x30, 0x37), (0x12, 0x27, 0x2e), (0x0f, 0x20, 0x27)]
CREST = (0x9c, 0xc4, 0xb8)
CREST_DIM = (0x5e, 0x8e, 0x88)
TROUGH = (0x0b, 0x18, 0x1e)


def save(name, pixels):
    Image.fromarray(pixels.astype(np.uint8)).save(os.path.join(FX, f'{name}.png'))
    print(name, pixels.shape[1], 'x', pixels.shape[0])


def wrap_dash(pixels, row, x, length, color, alpha):
    width = pixels.shape[1]
    for i in range(length):
        pixels[row, (x + i) % width] = (*color, alpha)


def deep(rng, width=128, height=20):
    pixels = np.zeros((height, width, 4))
    for row in range(height):
        band = DEEP[min(len(DEEP) - 1, row * len(DEEP) // height)]
        pixels[row, :] = (*band, 150 + min(70, row * 5))

    # long dark troughs between swells, shorter as they go deeper
    for row in range(2, height, 2):
        for _ in range(3 + row // 4):
            length = int(rng.integers(5, 16 - min(8, row // 2)))
            wrap_dash(pixels, row, int(rng.integers(0, width)), length, TROUGH, 200)

    for _ in range(14):
        row = int(rng.integers(1, 7))
        wrap_dash(pixels, row, int(rng.integers(0, width)), int(rng.integers(3, 9)), CREST_DIM, 150)

    return pixels


def ripple(rng, width=96, height=12):
    pixels = np.zeros((height, width, 4))
    for row in range(height):
        fade = 1 - row / height
        for _ in range(max(1, 6 - row // 2)):
            length = int(rng.integers(2, 8 - min(5, row // 2)))
            color = CREST if row < 3 else CREST_DIM
            wrap_dash(pixels, row, int(rng.integers(0, width)), length, color, int(210 * fade))

    return pixels


def reflection(rng, size, color, rows):
    """Crests of one light, widest near the surface, breaking up as they go down (on black)."""
    width, height = size
    pixels = np.zeros((height, width, 3))
    middle = width / 2
    for row in range(0, height, rows):
        fade = (1 - row / height) ** 1.4
        reach = max(1.0, middle * (1 - 0.55 * row / height))
        for _ in range(2 + int(3 * fade)):
            length = int(rng.integers(1, max(2, int(reach))))
            start = int(middle - reach + rng.integers(0, max(1, int(2 * reach - length))))
            bright = fade * rng.uniform(0.55, 1.0)
            pixels[row, max(0, start) : min(width, start + length)] = [c * bright for c in color]

    return pixels


def lamp_column(pixels, middle, color):
    """The lamp's own image: whole and widest at the surface, then in dashes further apart, each a pixel or two aside,
    narrower and dimmer as it goes down."""
    pixels[:len(LAMP_ROWS), middle - 5:middle + 6] = 0
    for row, (wide, aside, bright) in enumerate(LAMP_ROWS):
        left = middle - wide // 2 + aside
        pixels[row, left:left + wide, :3] = np.array(color) * bright
        pixels[row, left:left + wide, 3:] = 255
        if wide > 3:
            pixels[row, left + 1:left + wide - 1, :3] = np.minimum(255, np.array(color) * bright * 1.18)

    return pixels


def drain_glint(long):
    """One run of light on the still water in a drain, its ends dimmer (on black)."""
    pixels = np.zeros((2, long, 3))
    pixels[0, :] = GLINT
    pixels[0, [0, -1]] = [c * 0.5 for c in GLINT]
    pixels[1, 1:long // 2] = [c * 0.4 for c in GLINT]

    return pixels


def oval(rng, size, color, flecks):
    """A pool of light lying on a surface, brightest in its middle, with bright flecks (on black)."""
    width, height = size
    ys, xs = np.mgrid[:height, :width].astype(float)
    reach = ((xs - width / 2 + 0.5) / (width / 2)) ** 2 + ((ys - height / 2 + 0.5) / (height / 2)) ** 2
    level = np.clip(1 - reach, 0, 1) ** 1.2
    level = np.floor(level * 4) / 4
    pixels = level[..., None] * np.array(color, float)
    for _ in range(flecks):
        y, x = int(rng.integers(1, height - 1)), int(rng.integers(3, width - 4))
        if level[y, x] > 0.2:
            pixels[y, x:x + int(rng.integers(1, 4))] = color

    return pixels


# offsets along the pool (264 to 392) of what stands in or over it, and how it shows in the water; the lamp's lies
# clear of the stone at the pool's end
LEGS = [16, 25, 50, 61, 80, 89, 114, 125]
LEG = (20, 18, 20)
STONE = (40, 46, 52)
AMBER = (236, 156, 70)
# the lamp's image in the water, row by row: how wide, how far aside, how bright
LAMP_ROWS = ((7, 0, 1), (7, 0, 0.98), (6, 0, 0.92), (5, 1, 0.86), (5, 0, 0.8), (4, 0, 0.74), (0, 0, 0), (4, -1, 0.66), (3, 1, 0.6),
             (0, 0, 0), (3, 0, 0.52), (0, 0, 0), (2, -1, 0.46), (0, 0, 0), (0, 0, 0), (2, 1, 0.4))
GLINT = (150, 214, 200)
ROOT = (96, 110, 100)


def broken_column(pixels, x, color, rows, rng, width=2):
    """A reflection: whole under the surface, then broken into dashes that shift a pixel either way."""
    for row in range(1, rows):
        if row > 6 and rng.random() < row / rows * 0.7:
            continue

        shift = 0 if row < 4 else int(rng.integers(-1, 2))
        for i in range(width):
            column = x + shift + i
            if 0 <= column < pixels.shape[1]:
                pixels[row, column] = (*color, 235 - row * 5)


def mirror(rng, width=128, height=20):
    pixels = np.zeros((height, width, 4))
    for x in LEGS:
        broken_column(pixels, x, LEG, 16, rng, 3)

    broken_column(pixels, 62, STONE, 12, rng, 8)
    for x in (17, 93):
        broken_column(pixels, x, ROOT, 10, rng, 1)

    return lamp_column(pixels, 109, AMBER)


def main():
    rng = np.random.default_rng(22)
    save('dig-pool-deep', deep(rng))
    save('dig-pool-ripple', ripple(rng))
    save('dig-pool-day', reflection(rng, (44, 18), (200, 222, 230), 2))
    reflection(rng, (12, 16), AMBER, 2)
    save('dig-pool-lamp', lamp_column(np.zeros((16, 12, 3)), 6, AMBER) * 0.5)
    save('dig-pool-shaft', oval(rng, (44, 8), (190, 214, 220), 9))
    save('dig-day-heap', oval(rng, (64, 12), (170, 196, 206), 0))
    save('dig-pool-mirror', mirror(rng))
    save('dig-drain-glint-a', drain_glint(7))
    save('dig-drain-glint-b', drain_glint(4))


if __name__ == '__main__':
    main()
