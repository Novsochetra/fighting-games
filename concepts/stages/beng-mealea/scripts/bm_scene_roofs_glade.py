"""What stands in the forest's room under the roofs (bm_scene_roofs_inside.py): its trunks on three depths, the
lianas that hang before them, and the low sun that slants through it all. Every opening of the galleries shows some forty columns of it, so no forty of them are the haze alone."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise, ramp
from bm_scene_roofs_roots import way
from bm_scene_roofs_trees import gust

# the haze from the boughs down; then what stands in it, from far to near, each from its shade to its light
AIR = ramp('#dfd09a', '#c8cba0', '#aec1a4', '#9bb5a6')
FAR = ramp('#83a69f', '#95b2a0', '#b0bf9d', '#d0c996')
MID = ramp('#64908f', '#769f96', '#93af96', '#c0bb84', '#e0cb87')
NEAR = ramp('#4d7d86', '#5f8b89', '#7b9c86', '#9fab7c', '#c9b974', '#e3ca7f')
# the row the haze begins on under the boughs
HEAD = 140
# [on which column it comes in, how wide], and how far each goes over a row
RAYS, OVER = ((44, 9), (57, 3), (150, 6), (236, 11), (252, 3), (338, 7), (430, 10), (444, 3), (548, 8), (560, 3), (646, 10),
              (661, 4), (742, 7), (826, 10), (840, 3), (930, 7), (1016, 10), (1031, 3), (1120, 8), (1210, 9), (1224, 3)), 0.72


def trunk(out, points, widths, tones, seed, flare=0.0):
    """A stem that leans, the sun down its left where no leaf is before it, `flare` how much its foot spreads."""
    rows, middles = way(points)
    broken = noise((24, 240), (24, 7), seed)[:, 0]
    for number, (row, middle) in enumerate(zip(rows, middles)):
        across = widths[0] + (widths[1] - widths[0]) * number / len(rows)
        across *= 1 + flare * np.clip((number - len(rows) + 16) / 16, 0, 1) ** 2
        left, wide = int(round(middle - across / 2)), max(1, int(round(across)))
        for x in range(max(left, 0), min(left + wide, out.shape[1])):
            place = (x - left + 0.5) / wide
            step = (4 if broken[number] > -0.35 else 2) if x == left else 2 if place < 0.45 else 1 if place < 0.75 else 0
            out[row, x] = (*tones[min(step, len(tones) - 1)], 255)


def stems(out, seed, every, widths, tones, foot, flare=0.0):
    """A row of trunks, no two gaps alike, most of them leaning away from the wind."""
    random = np.random.default_rng(seed)
    x = -12
    while x < out.shape[1]:
        lean = random.uniform(-6, 20)
        points = [(x + lean, HEAD + 5), (x + lean * 0.7 + random.uniform(-2, 2), HEAD + 24), (x, foot)]
        wide = random.uniform(*widths)
        trunk(out, points, (wide, wide * 1.5), tones, int(random.integers(1 << 16)), flare)
        if random.random() < 0.6:
            side = random.choice((-1, 1))
            fork = [(x + lean + side * 13, HEAD + 5), (x + lean * 0.9 + side * 4, HEAD + 15), (x + lean * 0.66, HEAD + 29)]
            trunk(out, fork, (max(1, wide * 0.4), wide * 0.6), tones, int(random.integers(1 << 16)))

        x += int(random.uniform(*every))


def rays(out, foot):
    """The low sun through the boughs: whatever a ray crosses is one step lighter, and its lower edge is loose."""
    y, x = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    lit = np.zeros(x.shape, bool)
    for start, wide in RAYS:
        across = x - start - (y - HEAD) * OVER
        lit |= (across >= 0) & (across < wide - ((x + y) % 2) * (wide > 4))

    lit &= (y >= HEAD) & (y < foot - noise((x.shape[1], 24), (7, 24), 5)[:1] * 5)
    for tones, step in ((AIR, -1), (FAR, 1), (MID, 1)):
        found = np.abs(out[..., None, :3].astype(int) - tones[None, None].astype(int)).sum(-1)
        brighter = tones[np.clip(found.argmin(-1) + step, 0, len(tones) - 1)]
        there = lit & (found.min(-1) == 0)
        out[there, :3] = brighter[there]


def lianas(picture, seed, beat, most):
    """Thin stems let down out of the boughs, a leaf or two on each, their ends in the wind."""
    pixels = np.asarray(picture).copy()
    random = np.random.default_rng(seed)
    x = 6
    while x < picture.width - 6:
        long, aside, phase = int(random.integers(14, 34)), random.uniform(-4, 4), random.uniform(0, 6)
        for down in range(long):
            part = down / long
            column = int(round(x + aside * part ** 2 + np.sin(part * 4 + phase) * 1.2 + gust(x, beat, most(x)) * part))
            pixels[HEAD + 6 + down, column] = (*NEAR[1 if down % 7 else 0], 255)
            if down > 8 and (down + x) % 6 == 0:
                side = 1 if (down + x) % 12 else -1
                pixels[HEAD + 6 + down, [column + side, column + 2 * side]] = (*NEAR[3 if side < 0 else 2], 255)
                pixels[HEAD + 7 + down, column + side] = (*NEAR[1], 255)

        x += int(random.integers(13, 47))

    return Image.fromarray(pixels)
