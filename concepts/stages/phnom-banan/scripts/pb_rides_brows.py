"""The brow of rock where the Shrine Cave's own picture meets the wall of the fall: a straight joint
across the whole screen would show as he goes by, so a shelf with a ragged underside stands before it.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_rides_brows.py
"""
import numpy as np
from PIL import Image

from pb_art import save
from pb_kit_cave_matter import noise
from pb_rides_fall_ledges import drips

# rows over the joint and under it that it may take
OVER, UNDER = 16, 30
LIME = np.array([(0xa8, 0xbc, 0x9c), (0x6e, 0x94, 0x86), (0x42, 0x6e, 0x6e), (0x28, 0x4e, 0x56), (0x18, 0x36, 0x42), (0x0e, 0x24, 0x30)])
# its width, the spans of columns it runs over (the hole he falls through is clear), its seed
WIDE, SPANS, SEED = 624, [(0, 252), (344, 624)], 3


def edges(wide, seed):
    """Where the brow begins and ends in each column, in rows from the joint; it thins out at both ends."""
    size = (wide, 8)
    top = 7 + noise(size, (34, 400), seed)[4] * 7 + noise(size, (7, 400), seed + 1)[4] * 2
    foot = 7 + noise(size, (46, 400), seed + 2)[4] * 6 + drips(wide, 17, seed)
    ends = np.minimum(np.arange(wide), np.arange(wide)[::-1])
    thin = np.interp(ends, (0, 26), (0.1, 1))

    return (top.clip(3, OVER) * thin).round().astype(int), (foot.clip(4, UNDER) * thin).round().astype(int)


def brow():
    values = np.zeros((OVER + UNDER, WIDE, 4), np.uint8)
    grain = noise((WIDE, OVER + UNDER), (5, 14), SEED + 7) * 1.3 + noise((WIDE, OVER + UNDER), (40, 4), SEED + 8) * 0.8
    for left, right in SPANS:
        tops, feet = edges(right - left, SEED + left)
        for i, (top, foot) in enumerate(zip(tops, feet)):
            x = left + i
            rows = np.arange(OVER - top, OVER + foot)
            if not len(rows):
                continue

            down = (rows - rows[0]) / max(len(rows) - 1, 1)
            step = (1 + down * 3.6 + grain[rows, x]).clip(1, 5).astype(int)
            step[0] = 0
            step[-1] = 5
            values[rows, x, :3], values[rows, x, 3] = LIME[step], 255

    return Image.fromarray(values, 'RGBA')


if __name__ == '__main__':
    save(brow(), 'ride/pb-fall-brow.png')
