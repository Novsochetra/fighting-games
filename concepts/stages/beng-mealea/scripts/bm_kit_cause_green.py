"""What has grown on the causeway and what has fallen on it: moss that runs down from a joint, the green line the
water leaves on every foot, a few creepers, and the red lumps of the bank on its first step."""
import numpy as np

from bm_kit_cause_columns import WATER_LINE
from bm_kit_matter import noise
from bm_kit_rubble_blocks import block_tones, field_of
from bm_kit_rubble_great import laid_over
from bm_kit_turf import mat

# moss on the lip, in the world's columns: (first column, the row of the walk line, how wide, how far it hangs)
PADS = (
    (322, 176, 13, 5), (345, 168, 6, 3), (371, 160, 19, 6), (436, 160, 8, 4), (474, 176, 24, 5), (519, 176, 7, 3), (563, 160, 12, 6), (629, 160, 9, 4),
    (739, 152, 11, 5), (803, 152, 22, 7), (879, 152, 9, 4), (944, 152, 15, 6), (1094, 168, 10, 4), (1137, 168, 21, 5), (1203, 168, 9, 6), (1252, 168, 14, 4),
)
# creepers from under the kerb: (column, how far down, which way it sways)
CREEPERS = (
    (380, 17, 1), (427, 14, -1), (491, 9, 1), (573, 18, -1), (622, 15, 1), (729, 18, 1), (786, 21, -1), (815, 13, 1), (868, 19, 1), (931, 16, -1),
    (990, 20, 1), (1122, 17, -1), (1186, 14, 1), (1219, 18, -1),
)
# the bank's red lumps on the first step: (its middle's column and row, half its width and height, its lean)
LUMPS = ((306, 193, 6, 4.5, 0.1), (321, 190, 6.5, 4.5, -0.16), (311, 183.5, 7.5, 5, 0.22))
RED = dict(base=3.1, own=0.3, round=1.1, rough=0.15, broad=0, edge=1.7, joint=0.7, joint_tone=0.4)
OCHRE = ((344, 186), (532, 196), (1062, 190), (316, 206))


def moss(ground, seed):
    """Cushions on the lip, their locks as far down the next stone as rain runs; one thread of each goes on."""
    random = np.random.default_rng(seed)
    out = np.full(ground.solid.shape, np.nan)
    for x, top, wide, deep in PADS:
        walk = ground.beside(ground.tops, x, top)
        if walk is None:
            continue

        first, row = ground.at(x), walk + 2
        mat(out, (first, row), wide, dict(deep=(0.5, deep), light=4.4, falls=2.6), random)
        thread = first + int(random.integers(2, wide - 1))
        for down in range(int(random.integers(5, 10))):
            out[row + 2 + down, (thread + down // 4) % ground.width] = 2.9 - down * 0.2

    return out


def algae(ground, seen, seed):
    """What the water leaves on every foot: threads side by side from an uneven line, thin toward their ends."""
    width, height = ground.size
    wave = noise((width, 32), (9, 9), seed)[0] * 2.6 + noise((width, 32), (2.5, 9), seed + 1)[0] * 2.2
    top = WATER_LINE - ground.skip - 3 + np.round(wave).astype(int)
    long = np.round(4 + noise((width, 32), (2, 9), seed + 2)[0] * 5).astype(int)
    out = np.full((height, width), np.nan)
    for column in range(width):
        for down in range(max(long[column], 0)):
            out[top[column] + down, column] = 3.6 if down == 0 else 2.4 - down * 0.2

    return np.where(seen, out, np.nan)


def creepers(ground, seen):
    """Thin threads with a leaf here and there, each from the dark under the kerb."""
    out = np.full(ground.solid.shape, np.nan)
    for i, (x, long, way) in enumerate(CREEPERS):
        under = ground.beside(ground.undersides, x, 176)
        if under is None:
            continue

        column, top = ground.at(x), under - 4
        for down in range(long):
            at = column + round(way * 1.6 * np.sin(down * 0.33 + i))
            out[top + down, at] = 1.7
            if down % 5 == (i * 2) % 5 and down > 1:
                side = 1 if (down // 5 + i) % 2 else -1
                out[top + down, at + side] = 4.4 if side < 0 else 3.6
                out[top + down + 1, at + side] = 2.8

    seen |= ~np.isnan(out)

    return out


def crumbs(ground):
    """The red stones and soil of the bank where it slumped over the first step."""
    blocks = [(ground.at(x), y - ground.skip, *rest) for x, y, *rest in LUMPS]
    field = laid_over(field_of(ground.size, [], 1), blocks, 3)
    lumps = np.where(field['stone'] < 0, np.nan, np.nan_to_num(block_tones(field, RED, 5)))

    y, x = np.indices(ground.solid.shape)
    rough = noise((ground.width, len(y)), (4, 3), 3)
    slump = x - ground.at(304)
    top = 189 - ground.skip + slump * 0.35 + rough * 1.6
    soil = (slump >= 0) & (slump < 17 + rough * 4) & (y > top) & (y < WATER_LINE + 3 - ground.skip)
    earth = np.where(y - top < 1.2, 3.3, np.where(rough > 0.25, 2.5, 1.6))

    return dict(laterite=lumps, earth=np.where(soil, earth, np.nan))
