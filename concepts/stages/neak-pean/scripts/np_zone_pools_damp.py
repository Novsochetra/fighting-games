"""The small wet and the lamplight on the Four Pools' stones: puddles the emptied pool left, what seeps out
of a footing and drips from the raiders' bucket, the mud they tip into the lake, and the warmth their
cradle's torch throws on the roof, the posts and the kerb beside it.
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS
from np_layers_temple_kit import image, pixels

FOAM = [(62, 104, 88), (96, 138, 116), (140, 168, 142), (190, 204, 178)]
WET = (92, 78, 56)
SKY, GLINT = [(66, 72, 58), (98, 106, 82), (130, 134, 102)], [(206, 202, 164), (164, 166, 130)]
# the cradle's flame: its offset and its row on the screen, and how far its warmth is seen; and what stands
# round it to take that warmth, each picture with its left edge and its first row
FLAME, REACH = (1058, 56), 42
WARM = (255, 164, 84)
LIT = [('dress/pool-gantry', 1026, -14)]
KERB, KERB_END = 120, 1056


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def fbm(values, seed):
    """Smooth noise along one line, -1 to 1."""
    knots = np.random.default_rng(seed).uniform(-1, 1, 512)
    at = np.asarray(values, float) % 500
    low = np.floor(at).astype(int)
    share = at - low
    share = share * share * (3 - 2 * share)

    return knots[low] * (1 - share) + knots[low + 1] * share


def puddle(width, beat, seed):
    """What is left of the pool in a low place of its silt: a ragged patch of dark wet, the sky lying
    in it and one glint that walks."""
    out = blank(width, 6)
    ragged = fbm(np.arange(width) / 3.1, seed)
    for x in range(width):
        half = np.sqrt(max(0.0, 1 - (2 * x / (width - 1) - 1) ** 2))
        tall = int(round(half * 4 + ragged[x] * 1.4))
        if tall < 1:
            continue

        top = 5 - tall
        out[top:6, x] = (*WET, 255)
        if tall >= 3:
            out[top + 1, x] = (*SKY[0], 255)
            out[top + 2:5, x] = (*SKY[1 if (x + 2) % 11 < 7 else 2], 255)

    glint = 5 + beat * (width - 12) // 4
    for x, row, tone in ((glint, 3, 0), (glint + 1, 3, 0), (glint + 3, 4, 1)):
        if out[row, x, 3]:
            out[row, x] = (*GLINT[tone], 255)

    return image(out)


def weep(beat, beats=4):
    """5 by 10: what seeps out between a footing's stones and runs down to the lake."""
    out = blank(5, 10)
    for row in range(10):
        across = 2 + (row + beat) % beats // 2
        out[row, across] = (*FOAM[1 if (row + beat) % beats else 2], 255)
        if row > 3 and (row * 3 + beat) % 5 == 0:
            out[row, across - 1] = (*FOAM[1], 255)

    return image(out)


def drip(beat, beats=8):
    """Off the bucket's low corner, one drop after another down to the lake: 3 by 34."""
    out = blank(3, 34)
    for late in (0, 4):
        fallen = ((beat + late) % beats) / beats
        row = int(34 * fallen ** 1.7)
        out[row:row + 3, 1] = (*FOAM[3 if late else 2], 255)

    return image(out)


def mud():
    """The lake's edge gone brown where they tip what they dig: 210 by 20, thinning out to both sides."""
    out = blank(210, 20)
    for x in range(210):
        share = np.sin(np.pi * x / 209) ** 0.6
        for row in range(20):
            drift = fbm([(x + row * 5) / 23], 991)[0] * 0.25 + fbm([(x - row * 3) / 7], 993)[0] * 0.12
            level = share * (0.62 - row / 60) + drift - 0.1
            out[row, x] = (128, 108, 72, int(np.clip(np.floor(level * 6) / 6, 0, 0.6) * 255))

    out[out[..., 3] == 0] = 0

    return image(out)


def takes_light():
    """What stands within the flame's reach, so that none of its warmth hangs in the open sky."""
    whole = np.zeros((216, 1280), bool)
    for name, left, top in LIT:
        solid = pixels(Image.open(BACKDROPS / f'{name}.png').convert('RGBA'))[..., 3] > 0
        solid = solid[max(-top, 0):]
        whole[max(top, 0):max(top, 0) + solid.shape[0], left:left + solid.shape[1]] |= solid

    whole[KERB:, :KERB_END] = True

    return whole[FLAME[1] - REACH:FLAME[1] + REACH, FLAME[0] - REACH:FLAME[0] + REACH]


def torch_warm(beat):
    wide = REACH * 2
    rows, columns = np.mgrid[:wide, :wide] - REACH
    ragged = fbm(np.arange(wide * 2) / 4, 973 + beat)[rows + columns + wide - 1 - REACH] * 4
    away = np.hypot(columns, rows * 1.1) + ragged + (0, 2, 4)[beat]
    share = np.where(away < 14, 0.42, np.where(away < 26, 0.26, np.where(away < 39, 0.12, 0)))
    out = blank(wide, wide)
    out[..., :3] = WARM
    out[..., 3] = share * takes_light() * 255
    out[out[..., 3] == 0] = 0

    return image(out)


def layers():
    return {**{f'dress/pool-puddle{name}-{i}': puddle(width, i, seed) for name, width, seed in (('-wide', 34, 623),) for i in range(4)},
            **{f'dress/pool-weep-{i}': weep(i) for i in range(4)}, **{f'dress/pool-drip-{i}': drip(i) for i in range(8)},
            **{f'dress/pool-torch-warm-{i}': torch_warm(i) for i in range(3)}, 'dress/pool-mud': mud()}
