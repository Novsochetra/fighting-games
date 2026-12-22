"""The wet stones the sluice's channel wall stands on, under its bricks."""
import numpy as np

from pd_kit_masonry import courses
from pd_kit_matter import calmed, noise, paint, shaded
from pd_zone_fields_kit import MOSS, STONE

# up to this row of the recess
WET_FROM = 25
WET = dict(base=2.5, joint=0.5, joint_tone=0.9, round=0.35, own=0.35, rough=0.6, broad=0.4, edge=0.5, faint=0.2, patch=(30, 16))


def wet_stones(wide, tall):
    """Under the bricks the wall is squared stone, grey-green and shining with the water that runs down
    it: pale enough for who wades before it to be seen."""
    field = courses((wide, tall), (9, 11, 10, 12), (15, 24), 215, start=WET_FROM)
    tones = calmed(shaded(field, WET))
    random = np.random.default_rng(216)
    for x in random.choice(np.arange(2, wide - 2), 13, replace=False):
        first, long = WET_FROM + int(random.integers(0, 12)), int(random.integers(7, 26))
        tones[first:first + long, x] += 1.0
        tones[first + 2:first + long + 3, x + 1] -= 0.7
    pixels = paint(tones, STONE)
    algae = (noise((wide, tall), (6, 3), 217) + (np.arange(tall)[:, None] - 50) / 16 > 0.75)
    pixels[algae] = paint(tones - 0.8, MOSS)[algae]
    # the bricks over it come down between its stones
    pixels[:WET_FROM] = 0
    for left, long, down in ((9, 11, 4), (26, 9, 0), (58, 12, 4), (88, 8, 4)):
        pixels[WET_FROM:WET_FROM + down, left:left + long] = 0

    return pixels
