"""Heaps of fallen blocks behind the road, thrown as the ground kit's are (bm_kit_rubble_throw.py) but only
under a line, every block of them whole, so a heap has the outline of its own stones."""
import numpy as np

from bm_kit_rubble_blocks import block_tones, field_of
from bm_kit_rubble_throw import packed
from bm_scene_field_tones import in_tones, picture

FACE = dict(base=3.0, own=0.5, round=1.2, rough=0.35, broad=0.4, edge=1.6, joint=0.9, joint_tone=0.3)
STEPS = 7.0
PAD = 24


SORTS = (
    (1400, (11, 18), (7, 11), (0.05, 0.14, 0.26)), (2600, (6, 9), (4.2, 6), (0.08, 0.2, 0.4)),
    (4200, (3.4, 5), (2.8, 4), (0.1, 0.3, 0.6)), (5200, (1.9, 2.8), (1.7, 2.3), (0.2, 0.6)),
)


def heap(width, height, tops, seed, sorts=SORTS):
    """`tops`: the heap's line as (x, row). The light of its stones, 0 to 1; NaN is air."""
    size = (width + 2 * PAD, height + 2 * PAD)
    xs, rows = zip(*tops)
    under = np.interp(np.arange(size[0]) - PAD, xs, rows) + PAD
    beyond = np.arange(size[1])[:, None] < under[None]
    blocks = packed(size, sorts, seed, beyond)
    field = field_of(size, blocks, seed, wrap=False, grow=1.4)
    light = block_tones(field, FACE, seed) / STEPS
    # where no stone fits it is dark between them, not open
    inside = ~beyond & (np.arange(size[1])[:, None] > under[None] + 7)
    light[inside & np.isnan(light)] = 0.02

    return np.clip(light, 0, 1)[PAD:-PAD, PAD:-PAD]


def mossy(light, seed, share=0.5, deep=4):
    """Where moss lies: along the upper edge of whatever the heap has on top, and on some ledges."""
    random = np.random.default_rng(seed)
    height, width = light.shape
    moss = np.full(light.shape, np.nan)
    x = 0
    while x < width:
        long = int(random.integers(7, 24))
        if random.random() < share:
            for column in range(x, min(width, x + long)):
                solid = np.flatnonzero(~np.isnan(light[:, column]))
                if len(solid):
                    across = (column - x + 0.5) / long * 2 - 1
                    down = 1 + int(round(deep * (1 - across ** 2) ** 0.5 * random.uniform(0.6, 1.2)))
                    for step in range(-1, down):
                        row = solid[0] + step
                        if 0 <= row < height:
                            moss[row, column] = np.clip(0.95 - step / (deep + 1) * 0.6 + random.uniform(-0.1, 0.1), 0.2, 1)

        x += long + int(random.integers(2, 12))

    return moss


def shown(light, tones):
    return picture(in_tones(np.nan_to_num(light), tones), ~np.isnan(light))
