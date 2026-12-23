"""What two lamps throw on the old wall at the landing: the one in the post's niche and the one that burns on
its cane beyond the wall's broken end. Warm and close by them, cool in between."""
import numpy as np

from bm_glow import threshold
from bm_inks import MARIGOLD

WARM = np.array((255, 196, 104), float)
# how much of the stone's own colour gives way, ring by ring
SHARES = (0, 0.16, 0.3, 0.42)


def pool(shape, spot, reach):
    """Three rings round `spot`, sifted into each other."""
    row, column = np.mgrid[0:shape[0], 0:shape[1]]
    near = np.clip(1 - np.hypot((column - spot[0]) * 0.86, row - spot[1]) / reach, 0, 1) * 3.4

    return np.minimum(3, np.floor(near) + (threshold(*shape) < (near % 1 - 0.25) * 2)).astype(int)


def lamplit(rgb, tones, pools):
    """`rgb` in the light of `pools`: the joints stay as dark as they were."""
    rings = np.max(pools, axis=0)
    share = np.asarray(SHARES)[rings] * np.where(np.nan_to_num(tones) < 2.6, 0.4, 1)

    return rgb + (WARM * np.clip(rgb.mean(-1, keepdims=True) / 176, 0.35, 1) - rgb) * share[..., None]


def lamp(pixels, middle, foot):
    """A clay dish on the niche's sill, marigolds round it; its flame is one of the air's."""
    for x in range(-3, 4):
        pixels[foot, middle + x] = (*MARIGOLD[3 if x % 2 else 2], 255)

    for x in range(-2, 3):
        pixels[foot - 1, middle + x] = (150, 84, 48, 255)

    pixels[foot - 1, middle - 2] = (212, 140, 84, 255)


def cast(tones, roots):
    """The shade the roots throw on the stone behind them, down and to the right."""
    solid = np.asarray(roots)[..., 3] > 0
    fallen = np.zeros_like(solid)
    fallen[2:, 3:] = solid[:-2, :-3]
    shaded = fallen & (np.nan_to_num(tones) > 2.6)
    tones[shaded] = np.maximum(2.5, tones[shaded] - 1.5)
