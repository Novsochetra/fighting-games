"""The air of the Four Pools between the forest and the road's own trees: dusk under the roof of leaves,
deepest at the screen's top, and one clearing round the sanctuary where the day comes down. Soft light
only: every edge runs out to nothing, along the sun's own slant.
"""
import numpy as np

from np_layers_temple_kit import image
from np_zone_pools_stand import PAD, WIDE

DUSK, GOLD = (74, 92, 70), (255, 226, 160)
# rows down for each column to the right, as the shafts fall
SLANT = 0.42
# the clearing's middle, how far it is open to each side, and over how many columns it closes
CLEARING, OPEN, CLOSES = 836, 70, 190
# how deep the dusk lies at the top and at the foot, and how much gold stands in the clearing
TOP, FOOT, DAY = 0.3, 0.1, 0.2


def eased(share):
    share = np.clip(share, 0, 1)

    return share ** 2 * (3 - 2 * share)


def layers():
    rows, columns = np.mgrid[:216, :WIDE]
    away = np.abs(columns - PAD - rows * SLANT + 60 - CLEARING)
    shut = eased((away - OPEN) / CLOSES)
    dusk = (TOP + (FOOT - TOP) * eased(rows / 130)) * shut
    day = DAY * eased(1 - away / (OPEN + CLOSES * 0.5))
    alpha = dusk + day * (1 - dusk)
    colour = (np.array(DUSK) * dusk[..., None] + np.array(GOLD) * (day * (1 - dusk))[..., None]) / np.maximum(alpha, 1e-6)[..., None]
    values = np.zeros((216, WIDE, 4), np.uint8)
    values[..., :3] = np.round(colour)
    values[..., 3] = np.round(alpha * 255)

    return {'pool-air': image(values)}
