"""The last word on the colours of the Ravine's gorge (`sp_zone_ravine_gorge.py`), tone by tone: its orange rock goes down
to a dusty terracotta, so that far cliffs lie behind near timber and only a flame is orange, and its plum darks
turn to brown on the skyline and to the zone's blue-teal in the rock.
"""
import numpy as np

GREY = np.array([0.3, 0.59, 0.11])
SALMON = np.array([214, 170, 112], float)
# how much of the orange goes, and how much of the mesas' own colour comes instead
LESS, AIR = 0.4, 0.2
BROWN, TEAL = np.array([1.36, 1.06, 0.9]), np.array([0.92, 1.24, 1.36])
# over this row the darks are the dead tree's wood
SKYLINE = 76


def dusty(tones):
    """`tones` with the hottest of them the most changed"""
    red, green, blue = (tones[..., i:i + 1] for i in range(3))
    # dry grass is gold, and stays so
    hot = np.clip((red - green - 40) / 40, 0, 1) * np.clip((74 - green + blue) / 25, 0, 1) * (red > 110)
    grey = (tones @ GREY)[..., None]
    calm = grey + (tones - grey) * (1 - LESS)

    return tones + (calm + (SALMON - calm) * AIR - tones) * hot


def without_plum(tones):
    """what is dark and has less green than red and blue, by row"""
    red, green, blue = (tones[..., i] for i in range(3))
    dark = (tones.mean(axis=2) < 92) & (green < blue + 2) & (red > green + 2) | (tones.mean(axis=2) < 48)
    level = tones.mean(axis=2, keepdims=True)
    rows = np.arange(tones.shape[0])[:, None, None]
    maroon = (red > blue + 14)[..., None]
    turned = np.where((rows < SKYLINE) | maroon, level * BROWN, level * TEAL)

    return np.where(dark[..., None], tones * 0.25 + turned * 0.75, tones)


def settled(values):
    values[..., :3] = without_plum(dusty(values[..., :3]))
