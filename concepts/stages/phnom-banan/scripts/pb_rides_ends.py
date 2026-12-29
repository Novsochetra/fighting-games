"""The chimney's foot over the Deep, with the posts coming down to the floor, and the wheel its ropes run
on. Its upper end, in the paving of the five towers, is `pb_zone_towers_well.py`."""
import numpy as np

from pb_kit_cave_matter import line, on_ramps
from pb_rides_draw import HEMP, IRON, coloured, set_on
from pb_rides_hoist_wall import DECK
from pb_rides_landing import GUIDES, guide_post
from pb_rides_matter import RAMPS

HALF = 100
# the Deep's floor stands this far under its own first row where the hoist waits
FLOOR = 136


def foot(picture, open_):
    """The shaft's last rows hanging into the Deep behind its roof: broken off in points, darker as they
    go, so the way up opens out of the chamber's own dark."""
    left, wide, rows = DECK - HALF, HALF * 2, 74
    piece = picture[-rows:, left:left + wide][::-1].copy()
    random = np.random.default_rng(12)
    down = 30 + 16 * np.sin(np.arange(wide) / 17) + np.cumsum(random.normal(0, 1.5, wide)) * 0.35
    down += np.repeat(random.uniform(-9, 14, wide // 5 + 1), 5)[:wide]
    gone = np.arange(rows)[:, None] >= down[None]
    share = np.clip(np.arange(rows)[:, None] / np.maximum(down[None], 1), 0, 1)
    piece[..., :3] = (piece[..., :3] * (0.95 - 0.35 * share)[..., None]).astype(np.uint8)
    piece = on_ramps(piece, RAMPS)
    # it goes in behind the end of the roof, whose rock is cut no straighter
    ragged = 30 + line(rows, 9, 5) * 8 + line(rows, 3, 6) * 3
    piece[gone | (np.arange(wide)[None] < ragged[:, None])] = 0

    return piece


def posts():
    """The posts from the Deep's first row down to the floor the hoist waits on."""
    out = np.zeros((FLOOR, 200, 4), np.uint8)
    for number, x in enumerate(GUIDES):
        set_on(out, guide_post(FLOOR, 25 + number), 100 + x - DECK - 1, 0)

    return out


def wheel(size=15):
    y, x = np.mgrid[0:size, 0:size] - (size - 1) / 2
    far = np.hypot(x, y)
    tones = np.where(far <= size / 2, 3.2 - (x + y) / size * 2.4, np.nan)
    tones = np.where((far > size / 2 - 1.6) & ~np.isnan(tones), 1.2 - (x + y) / size * 1.8, tones)
    tones = np.where(np.abs(far - size * 0.27) < 0.6, 1.0, tones)
    out = coloured(tones, HEMP)
    out[size // 2 - 1:size // 2 + 2, size // 2 - 1:size // 2 + 2, :3] = IRON[3]

    return out
