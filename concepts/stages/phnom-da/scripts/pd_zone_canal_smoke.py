"""The outlying house's hearth in the storm: the rain beats its smoke down, so it lies over to the lee as it leaves the
thatch and goes off in thin level strands, gone before they reach the cloud."""
import numpy as np
from PIL import Image

from pd_back_water_kit import picture_of
from pd_fx_tools import threshold
from pd_zone_canal_things import drawn

SMOKE = (164, 178, 184)
WIDTH, HEIGHT = 58, 22
# where it leaves the thatch, on this picture
HOLE = (5, HEIGHT - 2)
FRAMES = 14
# each strand: when it leaves, a share of the loop, how far it is blown, how high it gets, half its length at its end
STRANDS = [(0.0, 41, 15, 8), (0.17, 30, 10, 7), (0.34, 44, 12, 9), (0.52, 34, 16, 6), (0.68, 38, 9, 8), (0.84, 27, 13, 6)]
THICKEST = 128


def puffs(frame):
    """Strands two rows deep at the most, longer and thinner as they go, their ends frayed into the rain."""
    rows, columns = np.mgrid[0:HEIGHT, 0:WIDTH]
    thick = np.zeros((HEIGHT, WIDTH))
    for leaves, blown, high, reach in STRANDS:
        age = (frame / FRAMES - leaves) % 1
        x, y = HOLE[0] + blown * age ** 0.9, round(HOLE[1] - high * age ** 0.6)
        along = np.abs(columns - x) / (2 + (reach - 2) * age)
        lies = (rows == y) | ((rows == y + 1) & (along < 0.6) & (age < 0.6))
        thick = np.maximum(thick, np.clip(1.5 - along * 1.2, 0, 1) * lies * (1 - age) ** 0.7)

    out = np.zeros((HEIGHT, WIDTH, 4))
    out[..., :3] = SMOKE
    out[..., 3] = np.where(threshold(thick.shape, 2) < thick * 1.7, np.ceil(thick * 3) / 3 * THICKEST, 0)

    return picture_of(out)


def puffs_strip():
    """Its frames side by side, as the flow of the layer `canal-smoke`."""
    return Image.fromarray(np.concatenate([np.array(puffs(frame)) for frame in range(FRAMES)], 1))


def nothing():
    """What the flow is laid on: a layer's own picture, which has to be there."""
    return picture_of(drawn(WIDTH, 8))
