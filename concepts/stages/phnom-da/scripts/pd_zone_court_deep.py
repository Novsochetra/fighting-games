"""What lies under the court's far edge: the flooded plain far below, its paddies and palm lines no
more than strokes in the gold air, and the tops of the clouds the hill stands over, lit along their
backs by the low sun; the clouds are a strip that joins at its ends and drifts."""
import random

import numpy as np
from PIL import Image

from pd_kit_matter import calmed, noise, paint, ramp

# the plain's far end against the sky, and the last row of it that ever shows
HORIZON, FOOT = 108, 132
FAR, NEAR, DULL = (238, 208, 146), (202, 176, 124), (196, 176, 132)
GLEAM, DIKE, PALM = (255, 238, 188), (172, 150, 106), (156, 138, 98)
CLOUD = ramp('#a58a78', '#b89a80', '#cdae88', '#e3c592', '#f6dca4', '#fff2ca')
WIDTH, HEIGHT = 504, 216


def plain(pixels, seed=2):
    """Flooded fields seen from high up: gleams of water between dikes, closer together the farther."""
    rng = random.Random(seed)
    width = pixels.shape[1]
    down = np.clip((np.arange(HORIZON, FOOT) - HORIZON) / 14, 0, 1)[:, None, None]
    dull = np.clip((np.arange(width) - 200) / 220, 0, 1)[None, :, None]
    far = np.array(FAR) + (np.array(DULL) - np.array(FAR)) * dull
    pixels[HORIZON:FOOT, :, :3] = far + (np.array(NEAR) - far) * down
    pixels[HORIZON:FOOT, :, 3] = 255
    for row in range(HORIZON, FOOT):
        near = row - HORIZON
        x = -rng.randint(0, 12)
        while x < width:
            run = rng.randint(4, 9 + near * 2)
            tone, share = ((GLEAM, 0.75) if rng.random() < 0.5 else (DIKE, 0.5))
            here = pixels[row, max(0, x):max(0, x + run), :3]
            here += (np.array(tone) - here) * share
            x += run + rng.randint(3, 12 + near * 2)


def palm_lines(pixels, seed=7):
    """Sugar palms along the dikes, three pixels tall, in uneven files with long breaks."""
    rng = random.Random(seed)
    for row in (HORIZON, HORIZON + 4, HORIZON + 9):
        x = rng.randint(0, 20)
        while x < pixels.shape[1] - 4:
            for _ in range(rng.randint(2, 6)):
                tall = 2 + (row > HORIZON) + rng.randint(0, 1)
                pixels[row - tall:row + 1, x % pixels.shape[1]] = (*PALM, 255)
                pixels[row - tall, max(0, x - 1):x + 2] = (*PALM, 255)
                x += rng.randint(4, 9)
            pixels[row, max(0, x - 30):x] = (*DIKE, 255)
            x += rng.randint(18, 60)


def crest(bank, seed):
    """The row of a bank's top on each column: heaps of round heads, big ones with small ones on their
    backs, the strip's two ends one."""
    rng = random.Random(seed)
    row, high, half, _ = bank
    columns = np.arange(WIDTH)
    billows = (noise((WIDTH, 8), (70, 8), seed)[0] + 1) / 2
    top = np.full(WIDTH, float(row))
    x = 0
    while x < WIDTH:
        wide = rng.uniform(0.6, 1.3) * half
        lift = high * billows[int(x) % WIDTH] ** 1.5 * rng.uniform(0.75, 1.1)
        apart = np.abs((columns - x + WIDTH / 2) % WIDTH - WIDTH / 2) / wide
        head = np.where(apart < 1, row - lift - np.sqrt(np.maximum(0, 1 - apart ** 2)) * wide * 0.62, HEIGHT)
        top = np.minimum(top, head)
        x += wide * rng.uniform(0.7, 1.2)

    return top.round()


# the banks from the farthest to the nearest: the row each lies on, how high it heaps, how wide a head
# of it is, and the share of the plain it leaves open
BANKS = ((113, 5, 5, 0.52), (119, 12, 8, 0.44), (125, 11, 9, 0.24))
ENDS = 22


def rounded_off(top, opened):
    """A bank's top bowed down to where it ends, `ENDS` columns long, so no bank breaks off in a wall."""
    columns = np.arange(WIDTH)
    apart = np.abs((columns[:, None] - np.flatnonzero(opened) + WIDTH / 2) % WIDTH - WIDTH / 2).min(1)
    short = 1 - np.clip(apart / ENDS, 0, 1)

    return (top + (FOOT - top) * (1 - np.sqrt(1 - short ** 2))).round()


def lit_bank(tones, bank, seed):
    """One bank: round heads bright along the backs they turn to the sun, their hollows in shade, going
    down into the mist the next one stands in."""
    opened = (noise((WIDTH, 8), (56, 8), seed + 9)[0] + 1) / 2 < bank[3]
    top = rounded_off(crest(bank, seed), opened)
    slope = np.clip(np.roll(top, 2) - np.roll(top, -2), -4, 4)
    grain = noise((WIDTH, HEIGHT), (6, 3), seed + 3)
    deep = bank[2] * 0.9
    for x in np.flatnonzero(~opened):
        for row in range(int(top[x]), FOOT):
            down = row - top[x]
            light = 5.3 - down / deep * 3.9 + slope[x] * 0.32
            mist = 0.9 + (down - deep) * 0.16
            tones[row, x] = max(light if down < deep * 1.2 else 0, min(mist, 2.6)) + grain[row, x] * 0.6 if down else 5.4


def cloud_tops(seed=61):
    tones = np.full((HEIGHT, WIDTH), np.nan)
    for i, bank in enumerate(BANKS):
        lit_bank(tones, bank, seed + i * 20)

    return Image.fromarray(paint(calmed(tones), CLOUD))


def deep(pixels):
    plain(pixels)
    palm_lines(pixels)
