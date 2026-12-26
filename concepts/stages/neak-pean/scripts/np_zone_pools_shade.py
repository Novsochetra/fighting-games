"""The light of the Four Pools, in two sheets laid over the road's own stones: `pool-shade`, the roof of
leaves lying on them in great soft shapes and the cast shade under each deck, and `pool-sun`, the places
the sun comes through to. Neither goes down into the lake, and no wall is shaded here: its painting is.

Columns are the zone's offsets plus `-LEFT`, rows the screen's. One colour, a few strengths of it, so
the stones under it keep their own.
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS
from np_layers_temple_kit import image
from np_pools_masonry import LEFT as STONE
from np_zone_pools_dapple import blank, clump

LEFT, RIGHT = -128, 1152
WIDE = RIGHT - LEFT
SHADE, SUN = (62, 112, 108), (255, 214, 128)
# strengths of the shade, lightest first
STEPS = np.array([0, 0.13, 0.24, 0.34])
# the lake's line
LAKE = 195
# each deck as the spec lays it: offset, width, rise, the row underfoot in its picture and its shade's depth
DECKS = {'poolRoot': (-128, 128, 88, 12, 34), 'poolDredge': (208, 112, 88, 23, 0), 'poolBridgeA': (448, 48, 80, 14, 12),
         'poolBridgeB': (496, 80, 72, 20, 14), 'poolBridgeC': (576, 48, 64, 14, 12)}
# the leaves' shapes on the stones: (x, y, half width, half height, strength)
CANOPY = [(-96, 104, 76, 44, 2), (-20, 150, 70, 40, 2), (166, 128, 34, 26, 1), (150, 176, 60, 26, 2),
          (386, 150, 30, 40, 1), (612, 164, 44, 34, 1), (520, 108, 40, 12, 1), (690, 160, 46, 30, 2),
          (1030, 124, 40, 18, 1), (950, 170, 40, 28, 1), (1026, 172, 40, 30, 2)]
# where the sun comes through: the first chapel's step, the dividing wall's top, the stone horse's kerb
PATCHES = [(96, 126, 40, 13), (424, 100, 26, 26), (980, 118, 38, 12)]


def solid(name):
    return np.asarray(Image.open(BACKDROPS / f'{name}.png').convert('RGBA'))[..., 3] > 0


def stones():
    """Where the road's own stones are drawn: its walls, the emptied pool's far side and its decks."""
    out = solid('dress/pool-stone')[:, LEFT - STONE:].copy()
    dry = solid('dress/pool-wall-dry')
    left = 553 - dry.shape[1] // 2 - LEFT
    out[184 - dry.shape[0]:184, left:left + dry.shape[1]] |= dry
    for name, (offset, wide, rise, walk, _) in DECKS.items():
        art = solid(f'decks/{name}')
        left, top = offset + wide // 2 - art.shape[1] // 2 - LEFT, 184 - rise - walk
        first = max(-left, 0)
        out[top:top + art.shape[0], left + first:left + art.shape[1]] |= art[:216 - top, first:]

    return out


def leafy(spots, seed):
    """Masks of leaf masses, their edges ragged with single leaves, and small gaps let into them."""
    rng = np.random.default_rng(seed)
    out = np.zeros((216, WIDE))
    for x, y, wide, tall, strength in spots:
        one, inner, gaps = blank(WIDE), blank(WIDE), blank(WIDE)
        clump(one, (x - LEFT, y), (wide, tall), [(1, 1, 1)], rng)
        clump(inner, (x - LEFT - 3, y - 2), (wide * 0.74, tall * 0.68), [(1, 1, 1)], rng)
        for _ in range(int(wide * tall / 260)):
            spot = (x - LEFT + rng.uniform(-0.8, 0.8) * wide, y + rng.uniform(-0.7, 0.5) * tall)
            clump(gaps, spot, (rng.uniform(3, 7), rng.uniform(2, 4)), [(1, 1, 1)], rng)

        level = np.where(inner[..., 3] > 0, strength, np.where(one[..., 3] > 0, max(strength - 1, 1), 0))
        out = np.maximum(out, np.where(gaps[..., 3] > 0, np.maximum(level - 2, 0), level))

    return out


def under_decks(out):
    """What a deck shuts out of the sun: a band under it, leaning to the right."""
    for offset, wide, rise, _, deep in DECKS.values():
        top = 184 - rise + 10
        for row in range(top, top + deep):
            left = offset - LEFT + (row - top) // 2
            out[row, max(left, 0):left + wide] += 1


def sheet(colour, alpha):
    out = np.zeros((216, WIDE, 4), np.uint8)
    out[..., :3] = colour
    out[..., 3] = (alpha * 255).astype(int)
    out[out[..., 3] == 0] = 0

    return image(out)


def layers():
    road, sunlit = stones(), leafy([(x, y, wide, tall, 2) for x, y, wide, tall in PATCHES], 911)
    level = leafy(CANOPY, 901)
    under_decks(level)
    level = np.where(sunlit > 0, 0, level)
    for one in (level, sunlit):
        one[~road] = 0
        one[LAKE:] = 0

    return {'dress/pool-shade': sheet(SHADE, STEPS[np.clip(level, 0, 3).astype(int)]),
            'dress/pool-sun': sheet(SUN, sunlit * 0.09)}
