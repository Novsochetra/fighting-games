"""Three small ends of the Ravine's rock and wood (`dress/ra-*.png`):

    ra-cave-end      the last stone of the store cave's roof, which hangs behind the straw that droops there: the
                     sky stood open through it
    ra-let-in-a, -b  stones that jut out of the straight far wall of the hollow under the road out
    ra-column        the old trunk under the rope bridge's far end: the day on its left, the lamp's light on its right
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_art import GAME
from sp_layers_west_kit import image, rgba, toned
from sp_zone_ravine_hems import block

TRUNK = GAME / 'backdrops/sambor-prei-kuk/dress/root-column-dark.png'
DAY, LAMP, HEART = np.array([232, 178, 112], float), np.array([222, 136, 66], float), (255, 214, 176)
# how far in from its edge each light reaches, step by step, and how much of it is left there
DAYLIT, LAMPLIT = ((2, 0.62), (4, 0.36), (8, 0.16)), ((2, 0.5), (5, 0.3), (9, 0.14))
# the row over which the lamp does not reach
OVER = 16


def lit_from(values, solid, colour, steps, left):
    """columns count from the trunk's own edge in each row, so that its bark shapes the light"""
    inward = np.cumsum(solid, axis=1) if left else np.cumsum(solid[:, ::-1], axis=1)[:, ::-1]
    done = ~solid
    for reach, share in steps:
        here = (inward <= reach) & ~done
        # the furrows stay dark
        light = values[here][:, :3].mean(axis=1, keepdims=True) / 90
        values[here, :3] = values[here, :3] * (1 - share) + colour * share * np.clip(light, 0.35, 1.25)
        done |= here


def column():
    values = rgba(toned(Image.open(TRUNK).convert('RGBA'), 1.08, 1.0, HEART))
    solid = (values[..., 3] > 200) & (values[..., :3].sum(axis=2) > 0)
    solid = ndimage.binary_opening(solid, np.ones((3, 3)))
    lower = solid & (np.arange(len(solid)) > OVER)[:, None]
    lit_from(values, lower, LAMP, LAMPLIT, False)
    lit_from(values, solid, DAY, DAYLIT, True)

    return image(values)


def build():
    return {
        'ra-cave-end': block('chip', 0.74, hanging=True, seed=3),
        'ra-let-in-a': block('nub', 0.8, seed=4), 'ra-let-in-b': block('chip', 0.74, over=True, seed=6),
        'ra-column': column(),
    }
