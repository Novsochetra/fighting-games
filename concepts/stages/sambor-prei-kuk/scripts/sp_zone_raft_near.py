"""What passes nearest the raft, in front of the fight: the boughs of the banks' trees over the water
at the start and the end, and the reeds and lotus standing in the near water.
"""
import numpy as np
from PIL import Image

from sp_layers_west_kit import folded, image, piece, rgba
from sp_layers_west_moat import DARK, FRONT, RIM
from sp_layers_west_plants import silhouette
from sp_zone_raft_creepers import creepers
from sp_zone_raft_leaves import BROAD, NEAR, clump, leaf, put, settled
from sp_zone_raft_lotus import cluster
from sp_zone_raft_sun import sunlit
from sp_zone_raft_trunk_growth import splintered

# the boughs are painted from this far left of the zone's start, the near water from this far into it
BOUGH_LEAD, SHORE_LEAD = 460, 100
SCREEN = 216


def crown(wide, tall, seed, ragged=0.5):
    """a bough's leaves off the screen's top: clumps hung at depths of their own with sky between them, the near ones
    in front, and twigs of a few leaves under them"""
    rng = np.random.default_rng(seed)
    out = np.zeros((tall + 26, wide, 4))
    for near in (False, True):
        x = 14 + near * 11
        while x < wide - 12:
            half = int(rng.integers(13, 24))
            # it thins toward both its ends
            share = min(1, (min(x, wide - x) + 14) / 60)
            deep = tall * share * (1 - ragged * rng.random() ** 1.4)
            top = 0 if not near else deep * rng.uniform(0.3, 0.6)
            box = (x, (top + deep) / 2, half * share ** 0.5, max(6, (deep - top) / 2), 2.7 + rng.uniform(0, 0.8) if near else 1.2)
            clump(out, box, NEAR, rng, BROAD)
            if near and rng.random() < 0.6:
                twig(out, x + int(rng.integers(-half, half) * 0.6), round(deep) - 4, int(rng.integers(8, 19)), rng)

            x += int(half * rng.uniform(1.0, 1.7))

    return image(settled(out))


def twig(out, x, top, long, rng):
    # it hangs, a leaf to each side in turn, smaller toward its tip, the ones on its left in the sun
    lean = rng.uniform(-0.3, 0.3)
    for i in range(long):
        put(out, round(x + lean * i), top + i, NEAR[1])
        if i % 4 == 3:
            side = 1 if i % 8 == 3 else -1
            leaf(out, round(x + lean * i) + side * 3, top + i, 4.2 if side < 0 else 2.2, NEAR, side > 0)


# (x from the zone's left wall, how wide, how far down it hangs, seed)
NEAR_BANK = [(-470, 296, 46, 3), (-236, 256, 50, 8), (-30, 174, 58, 14), (112, 112, 40, 21)]
FAR_BANK = [(1186, 152, 42, 5), (1300, 200, 52, 11)]


def boughs():
    leaves = Image.new('RGBA', (1960, 140))
    for x, wide, tall, seed in NEAR_BANK + FAR_BANK:
        leaves.alpha_composite(crown(wide, tall, seed), (x + BOUGH_LEAD, 0))

    out = creepers(leaves, BOUGH_LEAD)
    out.alpha_composite(leaves)

    return out


# what stands in the near water, x from the zone's left wall: painted reeds as (piece of the moat's front
# painting, x, rows sunk), and lotus drawn leaf by leaf as (parts for `cluster`, seed). Nothing stands where
# the banks' stone would pass behind it, at any place of the camera: the layer runs 1.3 times as fast
WATER_EDGES = 130, 1100
REEDS = [
    ('reeds', 276, 26), ('grass', 294, 10), ('reeds', 308, 36), ('post', 712, 22), ('reeds', 746, 32),
    ('grass', 986, 14), ('reeds', 1006, 28), ('reeds', 1040, 38),
]
HIGH, FOOT = 46, 46
LOTUS = [
    (136, 100, 3, [
        ('pad', 2, 38, 14), ('under', 28, 20, 22, FOOT, -0.05), ('bud', 44, 13, FOOT), ('leaf', 66, 27, 28, FOOT, 0.06),
        ('leaf', 18, 32, 20, FOOT, 0.05), ('open', 42, 24, FOOT), ('leaf', 46, 35, 16, FOOT, 0), ('pad', 78, 40, 20),
        ('pad', 28, 43, 12)]),
    (396, 122, 5, [
        ('leaf', 30, 29, 24, FOOT, 0.04), ('under', 54, 22, 26, FOOT, -0.04), ('open', 80, 21, FOOT),
        ('leaf', 88, 32, 22, FOOT, 0.08), ('leaf', 64, 34, 18, FOOT, -0.05), ('pad', 4, 41, 18), ('pad', 100, 39, 15)]),
    (556, 80, 9, [('pad', 2, 38, 12), ('pad', 20, 43, 20), ('leaf', 50, 32, 20, FOOT, -0.06), ('bud', 62, 24, FOOT), ('pad', 56, 41, 14)]),
    (640, 48, 11, [('pad', 4, 40, 16), ('pad', 26, 43, 11)]),
    (838, 116, 14, [
        ('pad', 0, 41, 16), ('leaf', 30, 34, 18, FOOT, -0.04), ('under', 74, 23, 24, FOOT, 0.05), ('leaf', 48, 25, 26, FOOT, -0.05),
        ('bud', 61, 15, FOOT), ('leaf', 88, 33, 20, FOOT, 0.03), ('open', 66, 30, FOOT), ('pad', 96, 42, 17)]),
    (1062, 44, 21, [('pad', 3, 38, 12), ('bud', 21, 30, FOOT), ('pad', 17, 43, 19)]),
]


# the darkest wood and reed heads take the water's own cool light instead of black: (as dark as this, its colour)
COOL = [(34, (30, 58, 66)), (46, (38, 68, 74)), (58, (50, 80, 82))]

# the mooring post in the bank's shade: its right side cool teal, never black, the sun down its left
POST = [(28, 54, 62), (36, 66, 72), (50, 80, 80), (84, 98, 80), (128, 124, 88), (172, 160, 112)]


def painted(name):
    if name == 'post':
        return splintered(sunlit(folded(piece('moat-front', FRONT[name]), 16), POST, bark=0.9, seed=4))

    values = rgba(silhouette(folded(piece('moat-front', FRONT[name]), 16), DARK, 0.34, RIM))
    light, solid = values[..., :3] @ (0.3, 0.59, 0.11), values[..., 3] > 0
    for most, colour in reversed(COOL):
        values[solid & (light < most), :3] = colour

    return image(values)


def shore():
    out = Image.new('RGBA', (WATER_EDGES[1] - SHORE_LEAD + 80, 216))
    for name, x, sunk in REEDS:
        cut = painted(name)
        box = (0, 0, cut.width, cut.height - sunk)
        out.alpha_composite(cut, (x - SHORE_LEAD - cut.width // 2, 216 + sunk - cut.height), box)

    for x, wide, seed, parts in LOTUS:
        out.alpha_composite(Image.fromarray(cluster(wide, HIGH, parts, seed), 'RGBA'), (x - SHORE_LEAD, 216 - HIGH))

    return out


def landing_front(width):
    # where the far landing meets the water, nothing past its edge: 62 columns along the picture
    out = Image.new('RGBA', (width, SCREEN))
    parts = [('pad', 0, 41, 15), ('under', 17, 33, 15, 46, 0.08), ('open', 29, 27, 46), ('leaf', 43, 32, 20, 46, 0.05), ('pad', 24, 43, 15)]
    out.alpha_composite(Image.fromarray(cluster(56, 46, parts, 31), 'RGBA'), (0, SCREEN - 46))
    reeds = painted('reeds')
    out.alpha_composite(reeds, (30, SCREEN + 34 - reeds.height), (0, 0, reeds.width, reeds.height - 34))
    assert not (rgba(out)[:, 62:, 3] > 0).any(), 'the lotus runs on over the bank'

    return out
