"""The last of the night's mist on the water: long low strips, solid in their middle and thinned out grain by grain to
their ends, wide enough to drift round for ever. Some lie along the far shore (`moat-mist`), others nearer
(`moat-mist-low`), and the two go opposite ways, each at its own pace."""
import numpy as np
from PIL import Image

from bm_glow import threshold
from bm_kit_matter import noise, ramp

WIDE, TALL = 768, 216
# the body of a strip, and the sun along its top
BODY, SUN = ramp('#e3efe0', '#f8f6de')
SOLID = 226
# (middle of a strip, its row, half its length, half its height)
BANKS = ((60, 149, 84, 3.4), (196, 154, 52, 2.2), (322, 148, 96, 3.8), (452, 155, 60, 2.2), (560, 149, 78, 3.2), (690, 153, 66, 2.6))
LOW = ((96, 166, 70, 2.2), (330, 169, 92, 2.6), (560, 165, 60, 2))


def mist(banks=BANKS, seed=3):
    y, x = np.mgrid[0:TALL, 0:WIDE]
    # the same at both ends, so it meets itself as it goes round
    drawn = lambda size, at: (lambda grain: np.where(x < 64, grain * x / 64 + np.roll(grain, 64, 1) * (1 - x / 64), grain))(noise((WIDE, TALL), size, at))
    grain = drawn((22, 1.6), seed) * 0.45 + drawn((64, 5), seed + 1) * 0.4
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    for middle, row, half, high in banks:
        across = np.abs((x - middle + WIDE / 2) % WIDE - WIDE / 2) / half
        there = 1.25 - np.hypot(across, (y - row) / high) + grain * 0.5
        on = there * 1.7 > threshold(TALL, WIDE)
        out[on, :3], out[on, 3] = BODY, SOLID
        out[on & (y < row - high * 0.3) & (there > 0.35), :3] = SUN

    return Image.fromarray(out)
