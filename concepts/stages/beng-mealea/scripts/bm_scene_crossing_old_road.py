"""What is left of the old causeway out on the open water: a length of it whole on its three columns, its
broken end a step lower, and columns alone. Each stands in the moat at a depth of its own. Decks: the row a
fighter stands on is `WALK`."""
import numpy as np
from PIL import Image

from bm_art import without_specks
from bm_inks import OUTLINE, SUN
from bm_kit_matter import noise
from bm_scene_crossing_deck import DEEP, band, broken, capital, hanging, paving
from bm_scene_crossing_drowned import drowned
from bm_scene_crossing_moss import creepers, cushions, tufts
from bm_scene_crossing_parts import sunlit
from bm_scene_crossing_pillars import Stones, eight_sided, ringed, slipped, split, turned
from bm_scene_crossing_under import shaded_heads, shaded_water

# rows over a deck's walk line that moss and ferns may take
WALK = 10
# the water's surface before the raft, in rows under the road
WATER = 12
# how far down under that a thing is still seen, and the air at each side of a deck
UNDER, ROOM = 20, 4


def lined(image, top=True):
    """A line of the moat's outline ink round it. Without `top` whatever looks up at the sky has none: the
    lip a fighter walks on stays the brightest line of the stone."""
    pixels = np.asarray(image).copy()
    solid = np.pad(pixels[..., 3] > 0, 1)
    above = solid[:-2, 1:-1] if top else True
    held = above & solid[2:, 1:-1] & solid[1:-1, :-2] & solid[1:-1, 2:]
    pixels[solid[1:-1, 1:-1] & ~held] = (*OUTLINE['moat'], 255)

    return Image.fromarray(pixels)


def wetted(stones, line, seed):
    """The stone is dark as far up as the water laps it, never in one level line, and over that lies the
    green that the wet leaves behind."""
    lap = noise((max(24, stones.tones.shape[1]), 2), (7, 2), seed)[0]
    for x in range(stones.tones.shape[1]):
        high = 4 + round(lap[x] * 2.4)
        stones.add(slice(line - high, line), slice(x, x + 1), -1.5)
        face = stones.tones[line - high - 2:line - high, x]
        if not np.isnan(face).any():
            for up in range(1 + (lap[x] > 0)):
                stones.put(line - high - 1 - up, x, (np.clip(face[1 - up] - 0.6, 1, 4),), 'moss')

    return stones


def finished(stones, rise, seed, moss=(), grass=(), roots=(), vines=(), nearer=0):
    """`moss`, `grass`, `roots` and `vines` are where they have settled on it, from the deck's left end;
    `nearer` is how many rows lower than the rest it goes into the water, being closer to the viewer."""
    line = WALK + rise + WATER + nearer
    wetted(cushions(stones, [(ROOM + left, ROOM + right, thick) for left, right, thick in moss], seed), line, seed)
    whole = sunlit(lined(stones.painted(), False), SUN['moat'], 0.3, 1)
    whole = hanging(whole, [(ROOM + x, long) for x, long in roots], WALK + DEEP - 1, seed)
    whole = creepers(whole, [(ROOM + x, long) for x, long in vines], WALK + DEEP - 1, seed)

    return drowned(without_specks(tufts(whole, [(ROOM + x, tall) for x, tall in grass], seed), 8), line, seed)


def road(wide, rise, columns, seed, torn=()):
    """A length of road `rise` over the raft's deck on `columns`, each (its middle, what it is, the tiers of
    its capital). `torn` names the ends that are broken off."""
    random = np.random.default_rng(seed)
    foot, span = WALK + rise + WATER + UNDER, (ROOM, ROOM + wide)
    stones = Stones(wide + ROOM * 2, foot)
    under = WALK + DEEP
    for middle, shaft, tiers in columns:
        first = under + sum(tall for _, tall in tiers)
        shaft(stones, ROOM + middle, first, foot)
        stones.add(slice(first, first + 3), slice(ROOM + middle - 11, ROOM + middle + 12), -1.0)
        capital(stones, ROOM + middle, under, tiers)
        shaded_heads(stones, under, ROOM + middle, 14)

    band(stones, span, WALK)
    paving(stones, span, WALK, random)
    for side in torn:
        broken(stones, side, span, WALK, random)

    return stones


def lone():
    columns = ((11, ringed, ((13, 3), (11, 3), (10, 2))), (41, slipped, ((14, 4), (11, 2), (9, 2))), (70, split, ((12, 2), (11, 3), (10, 3))))
    stones = road(82, 40, columns, 3, ('right',))

    whole = finished(stones, 40, 3, ((0, 27, 5), (56, 65, 3)), ((5, 6), (9, 4), (60, 5)), ((56, 17), (78, 31)), ((24, 21), (29, 9), (53, 8), (74, 13), (82, 22)), nearer=1)

    return shaded_water(whole, WALK + 40 + WATER + 1, (ROOM + 4, ROOM + 84), 5)


def broken_end():
    stones = road(34, 24, ((20, eight_sided, ((12, 3), (10, 2))),), 7, ('left',))

    return finished(stones, 24, 7, ((1, 22, 6),), ((6, 7), (16, 5)), (), ((8, 13),), nearer=-2)


def alone(rise=32):
    """A column by itself, its capital wide enough to stand on."""
    stones = road(30, rise, ((15, turned, ((13, 3), (12, 2), (10, 3))),), 12)

    return finished(stones, rise, 12, ((20, 31, 3),), ((27, 5),), nearer=2)
