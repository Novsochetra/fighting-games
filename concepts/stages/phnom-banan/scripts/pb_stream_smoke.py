"""A pot's low cloud of smoke: heaped round puffs of three sizes that roll up out of its foot, lit
from the upper left, with small ones creeping over the floor at its feet. Every pixel is solid: its
edges break in puffs, not by going see-through. Three rows of twelve pictures: it wells up out of
the broken pot, rolls (a loop), and comes apart; then the same three again, sunk to the bats' dark.

    ~/flux3-env/bin/python pb_stream_smoke.py [trial folder]
"""
import sys

import numpy as np
from PIL import Image

from pb_art import save

CELL = (128, 64)
FRAMES = 12
FOOT = 60
# from the painting, its pink taken out: the rim, the shade, the body and the light on top
EDGE = (70, 82, 86, 255)
SHADE = (108, 120, 118, 255)
BODY = (146, 154, 144, 255)
LIGHT = (192, 194, 174, 255)
# a puff is big in the heart of the cloud, middling round it and small at its ends
SIZES = (13.5, 10, 6.5)


def puffs():
    """Each puff's column, its size, where in the roll it begins, how it sways and how soon it goes."""
    rng = np.random.default_rng(12)
    found = []
    for i in range(17):
        side = (i + 0.5) / 17 * 2 - 1
        size = SIZES[min(2, int(abs(side) * 3))] + (1.5 if i % 3 == 0 else 0)
        found.append((side * 45 + rng.uniform(-3, 3), size, (i * 0.381966) % 1, rng.uniform(-1, 1), rng.uniform(1.05, 1.7)))

    return found


PUFFS = puffs()


def feet(frame, full, gone):
    """Small puffs on the floor, each creeping out from under the cloud and sinking into it again."""
    found = []
    for i in range(15):
        side = (i + 0.5) / 15 * 2 - 1
        age = (frame / FRAMES + i * 0.618) % 1
        reach = side * (50 + 7 * age) * (0.3 + 0.7 * full)
        radius = (2.2 + 3 * np.sin(np.pi * age)) * full * max(0, 1 - gone * 1.3)
        found.append((CELL[0] / 2 + reach, FOOT - radius * 0.5 + (i % 3) - 1, radius))

    return found


def discs(frame, full, gone):
    """The puffs of one picture: x, y, radius. `full` is how much of the cloud there is, `gone` how
    much of it has come apart: each puff shrinks on its own time and drifts up and away."""
    found = feet(frame, full, gone)
    for i, (column, size, begins, sway, soon) in enumerate(PUFFS):
        age = (frame / FRAMES + begins) % 1
        left = max(0, 1 - gone * soon) ** 0.45
        spread = CELL[0] / 2 + column * (0.35 + 0.65 * full) * (1 + gone * 0.24)
        # it swells out of the foot, climbs and shrinks away at the top, so the roll has no seam
        radius = size * np.sin(np.pi * (0.1 + 0.82 * age)) ** 0.6 * full * left
        rise = age * size * 1.6 * (0.5 + 0.5 * full) + gone * size * 0.9
        found.append((spread + sway * age * 6, FOOT - size * 0.3 - rise, radius))
        if i % 2 == 0:
            found.append((spread, FOOT - 1 - gone * size * 0.4, size * 0.72 * full * left))

    return [disc for disc in found if disc[2] > 1.4]


def rimmed(out, solid):
    """A dark line round the whole heap, heavier under it than over it."""
    air = ~solid
    around = np.zeros_like(solid)
    around[1:] |= air[:-1]
    around[:-1] |= air[1:]
    around[:, 1:] |= air[:, :-1]
    around[:, :-1] |= air[:, 1:]
    out[solid & around] = EDGE

    under = np.zeros_like(solid)
    under[:-2] = air[2:]
    out[solid & under] = EDGE


def drawn(found, gone=0):
    """Back to front, the lower the nearer: each puff a round of its own, light on its upper left.
    Coming apart they draw out flat into wisps, lose their light and break up pixel by pixel."""
    ys, xs = np.mgrid[0:CELL[1], 0:CELL[0]]
    out = np.zeros((CELL[1], CELL[0], 4), np.uint8)
    solid = np.zeros((CELL[1], CELL[0]), bool)
    flat = 1.06 + gone * 1.5
    # where it meets the floor, never a ruled line
    ground = FOOT + np.round(1.3 * np.sin(xs * 0.37) + 1.1 * np.sin(xs * 0.91 + 2))
    for x, y, radius in sorted(found, key=lambda disc: disc[1] + disc[2] * 0.4):
        far = np.hypot(xs - x, (ys - y) * flat)
        mine = (far <= radius) & (ys <= ground)
        lit = np.hypot(xs - x + radius * 0.32, ys - y + radius * 0.4) / radius
        out[mine] = SHADE
        out[mine & (lit < 1.02 - gone * 0.4)] = BODY
        out[mine & (lit < 0.6 - gone)] = LIGHT
        solid |= mine

    rimmed(out, solid)
    if gone > 0.55:
        out[((xs + ys) % 2 == 0) & (out[..., 2] <= SHADE[2])] = 0

    return Image.fromarray(out)


def sunk(picture):
    """The same cloud while the bats have the light: its own shades sunk towards the dark's slate."""
    pixels = np.asarray(picture).astype(float)
    pixels[..., :3] = pixels[..., :3] * 0.4 + np.array([26, 44, 54]) * 0.6

    return Image.fromarray(pixels.round().astype(np.uint8))


def sheet_of():
    out = Image.new('RGBA', (CELL[0] * FRAMES, CELL[1] * 6))
    for frame in range(FRAMES):
        share = (frame + 1) / FRAMES
        welling = 1 - (1 - share) ** 2.4
        for row, picture in enumerate((
            drawn(discs(frame, welling, 0)),
            drawn(discs(frame, 1, 0)),
            drawn(discs(frame, 1, share * 0.94), share),
        )):
            out.alpha_composite(picture, (frame * CELL[0], row * CELL[1]))
            out.alpha_composite(sunk(picture), (frame * CELL[0], (row + 3) * CELL[1]))

    return out


if __name__ == '__main__':
    print(save(sheet_of(), f'{sys.argv[1]}/smoke-cloud.png' if len(sys.argv) > 1 else 'fx/smoke-cloud.png'))
