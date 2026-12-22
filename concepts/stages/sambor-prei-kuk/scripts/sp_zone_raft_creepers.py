"""The creepers and roots let down from the boughs nearest the eye at either end of the Old Moat's ride, each out of the
leaves over it. Called by sp_zone_raft_near.py.
"""
import numpy as np
from PIL import Image

from sp_art import GAME
from sp_layers_west_kit import image, rgba

DRESS = GAME / 'backdrops/sambor-prei-kuk/dress'
ROOT = [(36, 58, 62), (56, 78, 72), (84, 100, 78), (116, 122, 88), (150, 148, 106)]
# (creeper, x); each starts inside the leaves over it, never from the open sky
CREEPERS = [
    ('hang-creep', -128), ('hang-fig-48', -84), ('hang-creep-48', 10), ('hang-creep-48', 134), ('hang-creep-32', 1262),
    ('hang-fig-48', 1346), ('hang-creep-48', 1400),
]
# how far up into the leaves a creeper's first row lies
HIDDEN = 7


def hung(name):
    # a root in the shade of the leaves it comes out of, not pale against the sky
    creeper = Image.open(DRESS / f'{name}.png').convert('RGBA')
    if 'fig' not in name:
        return creeper

    values = rgba(creeper)
    ranks = np.digitize(values[..., :3] @ (0.3, 0.59, 0.11), (84, 124, 164, 200))
    values[..., :3] = np.array(ROOT, float)[ranks]

    return image(values)


def hanging(leaves, creeper, middle):
    """the row its top goes on: over the lowest leaf of every column its own top is wide"""
    top = np.flatnonzero((rgba(creeper)[:4, :, 3] > 0).any(axis=0)) + middle - creeper.width // 2
    covered = rgba(leaves)[:, top[0]:top[-1] + 1, 3] > 0
    lowest = covered.shape[0] - 1 - covered[::-1].argmax(axis=0)

    return max(0, int(lowest.min()) - HIDDEN)


def creepers(leaves, lead):
    """`leaves`: the boughs' picture, painted from `lead` left of the zone's start"""
    out = Image.new('RGBA', leaves.size)
    for name, x in CREEPERS:
        creeper = hung(name)
        out.alpha_composite(creeper, (x + lead - creeper.width // 2, hanging(leaves, creeper, x + lead)))

    return out
