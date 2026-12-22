"""An old spout let through a wall, and water that thins to spray as it comes down one."""
import numpy as np

import pd_fx_falls as falls
from pd_fx_tools import wavy
from pd_kit_court import SAND
from pd_kit_matter import noise

FALL = 92


def spout(picture, spot):
    """A sandstone trough let through the brick: its lintel, the dark of its mouth, the lip the water has worn, and
    the stain it has left down the wall."""
    x, wide, row, reach = spot
    rng = np.random.default_rng(x)
    left, right = x - 4, x + wide + 4
    grain = noise((64, 16), (4, 3), x)[:16, : right - left] * 0.6
    stone = np.full((13, right - left), 3.4) + grain[:13] + rng.normal(0, 0.12, (13, right - left))
    stone[0], stone[-1] = 5.4, 0.6
    stone[4], stone[:, 0], stone[:, -1] = 1.6, 4.6, 0.8
    stone[5:9, 3:-3] = 0
    stone[9, 2:-2] = 5.2
    stone[0, : int(rng.integers(1, 4))] = stone[1, -2:] = np.nan
    there = ~np.isnan(stone)
    steps = np.clip(np.nan_to_num(stone).round().astype(int), 0, 6)
    picture[row - 9 : row + 4, left:right, :3][there] = SAND[steps[there]]
    for column in range(left - 1, right + 1):
        long = int((FALL * reach + 14) * rng.uniform(0.6, 1.0))
        stain = picture[row + 4 : row + 4 + long, column]
        stain[..., :3] = (stain[..., :3] * 0.74).astype(np.uint8)


def torn_fall(size, holds, frame, seed):
    """Water down a wall's face, whole for about `holds` rows, then thinning to spray."""
    wide, high = size
    water = falls.column(wide, high, frame, seed=seed)
    ends = holds * (0.8 + 0.2 * wavy((1, wide), 4, 1, seed)[0])
    torn = np.roll(wavy((48, wide), 1.4, 6, seed + 1), 12 * frame, axis=0)
    torn = np.tile(torn, (high // 48 + 1, 1))[:high]
    gone = np.arange(high)[:, None] / ends[None] > 0.7 + 0.3 * (torn + 1) / 2
    water[..., 3] = np.where(gone, 0, water[..., 3])

    return water
