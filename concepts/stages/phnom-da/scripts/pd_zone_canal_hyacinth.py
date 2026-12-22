"""Water hyacinth that rides down the old canal on the flood, drawn on the game's own pixels."""
import numpy as np

from pd_back_water_kit import picture_of
from pd_zone_canal_things import drawn


def hyacinth(width, tones, seed, bloom=None):
    """A raft of water hyacinth: round leaves standing on a dark mat, highest in the middle, its foot
    level on the water; `bloom` sets a few flower heads in it."""
    chance = np.random.default_rng(seed)
    height = 13
    pixels = drawn(width, height)
    for x in range(1, width - 1):
        end = min(x, width - 1 - x)
        if end > 5 or chance.random() < end / 6:
            pixels[height - 1 - int(chance.integers(0, 2)):height, x] = (*tones[int(chance.random() < 0.4)], 255)

    spots = sorted(((int(chance.integers(2, width - 5)), chance.random()) for _ in range(round(width * 0.9))),
                   key=lambda spot: -spot[1])
    for x, share in spots:
        end = min(x, width - 5 - x)
        row = height - 3 - round(share * min(end / 5, 1) * 7)
        tone = tones[1 + int(chance.choice(3, p=[0.4, 0.4, 0.2]))]
        leaf(pixels, x, row, tone, tones[0])

    for x in chance.integers(8, max(width - 8, 9), 3 if bloom else 0):
        pixels[2:4, x:x + 2] = (*bloom, 255)
        pixels[1, x] = (*bloom, 255)

    return picture_of(pixels)


def leaf(pixels, x, y, tone, dark):
    pixels[y, x:x + 3] = (*tone, 255)
    pixels[y + 1, x:x + 4] = (*tone, 255)
    pixels[y + 2, x + 1:x + 3] = (*dark, 255)
