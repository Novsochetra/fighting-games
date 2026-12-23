"""What the raiders built against, seen between their timbers, and the green that has come up their posts since."""
import numpy as np

from bm_kit_atlas import stacked
from bm_kit_matter import noise, paint
from bm_kit_rubble_blocks import block_tones, field_of
from bm_kit_rubble_throw import packed

SORTS = ((420, (7, 12), (5, 8), np.radians((0, 7, 15, 24))), (500, (3.5, 6), (3, 5), np.radians((0, 12, 30))))
DEEP = dict(base=1.5, own=0.3, round=0.5, rough=0.1, broad=0.3, edge=0.9, joint=0.6, joint_tone=0.2)


def behind(ground, stones, green):
    """The field's own blocks, two steps down in the shade."""
    field = field_of(ground.size, packed(ground.size, SORTS, 7), 8)
    tones = np.nan_to_num(block_tones(field, DEEP, 9), nan=0.2)
    moss = np.where((field['stone'] >= 0) & (field['near'] < 1.2) & (noise(ground.size, (30, 20), 4) > 0.1), 1.4, np.nan)

    return stacked(paint(tones, stones), paint(moss, green))


def feet_green(frame, ground):
    """Moss that has begun at the foot of things: thick on the ground, threads of it up the grain."""
    rows = np.arange(len(frame.tones))[:, None] + ground.skip
    top = np.round(214 - noise(ground.size, (2.5, 60), 11)[0] * 3 - noise(ground.size, (34, 60), 12)[0] * 5)[None]
    mine = (rows >= top) & (rows < top + 5 + np.round(frame.upright * 5)) & ~np.isnan(frame.tones)
    # in patches, never a string of it from post to post
    mine &= noise(ground.size, (19, 60), 13)[:1] > 0.05

    return np.where(mine, np.where(rows == top, 3.1, np.where(rows < top + 3, 2.2, 1.2 + (frame.upright > 0.3) * 0.7)), np.nan)
