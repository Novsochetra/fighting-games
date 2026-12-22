"""The hill itself, over the Brick Terraces: its tower on the terraces that climb to it, brick walls and stone
stairs in the wood, going on up to the right behind the last wall he is hauled up. Pale while the rain lasts,
warm once the cloud tears over the gate."""
import random

import numpy as np
from PIL import Image

from pd_art import graded
from pd_hill_cut import bare_hill, hill
from pd_hill_kit import canvas, fewer_colours, hazed, rgba, stand
from pd_hill_pieces import piece
from pd_hill_stone import grass_strip, grassed, vines
from pd_kit_matter import noise
from pd_kit_terrace import PAVING
from pd_zone_terraces_wall import GOLD, GROUND, Wall, shifted, small_matter

AIR = (184, 198, 190)
LIT_AIR = (232, 212, 166)
WIDE = 506
# the tower's middle and the row its plinth stands on: so that the whole of it, crown and door, is seen
# between the posts of the raiders' gate and under their log
MIDDLE, PLINTH = 300, 118
# the painted hill's rows down to the plinth's foot, and the plinth's own reach either way
TOWER_ROWS, REACH = 91, 42

# the terraces, one over the other up the hill: [from, to, the rise of its top at each step]
FLIGHT = 5


def climbing(left, right, low, high, tread=6):
    """A stair in a wall's top, from `low` to `high`, between `left` and `right`."""
    count = (high - low) // FLIGHT
    first = right - count * tread

    return [(left, low), *((first + i * tread, low + (i + 1) * FLIGHT) for i in range(count))]


WALLS = (
    (56, 232, climbing(56, 232, 24, 44), 61),
    (150, WIDE, climbing(150, 250, 46, 66), 62),
    (352, WIDE, climbing(352, 420, 66, 96), 63),
)


def terrace(left, right, heights, seed):
    """A retaining wall of the old terraces: small brick under a coping of stone, its lower part gone green."""
    wall = Wall(left, right, heights, foot=-32, seed=seed, matter=small_matter(seed))
    top = wall.solid & (wall.under < 3)
    wall.lay(top, np.where(wall.under == 0, 5.4, 3.8 - wall.under * 0.8), PAVING)
    lit = wall.solid & ~shifted(wall.solid, (0, 1))
    wall.lay(lit, np.full(lit.shape, 2.0), GOLD, 0.35)
    wall.darken(wall.solid & (wall.under >= 3) & (wall.under < 6), 0.4)
    damp = noise((WIDE, 192), (22, 14), seed)[:wall.height, :wall.width] + wall.under / 60
    wall.darken(wall.solid & (wall.under > 6) & (damp > 0.9), 0.4, (58, 74, 50))

    return wall


def laid(scene, wall):
    picture = wall.picture()
    top = max(-wall.top, 0)
    scene.alpha_composite(picture.crop((0, top, picture.width, min(picture.height, scene.height - wall.top))), (wall.left, max(wall.top, 0)))


# what grows on each terrace, before its wall is laid: [name, how wide its painting, left, foot, turned over]
WOOD = (
    (('frangipani', 170, 66, 164, False), ('bamboo', 150, 122, 156, False), ('palm', 190, 92, 160, True)),
    (('frangipani-bare', 150, 162, 142, True), ('shrine-tree', 150, 200, 138, False)),
    (('palm', 210, 372, 124, False), ('frangipani', 170, 392, 122, True), ('bamboo', 160, 452, 104, True), ('frangipani-bare', 170, 420, 100, False)),
)


def tower_alone():
    """The painted tower on its plinth, with its two trees and the grass, without the hill under them."""
    whole = np.asarray(hill(312)).copy()
    whole[TOWER_ROWS:] = 0
    middle = int(np.flatnonzero(whole[6, :, 3]).mean())
    whole[84:, :middle - REACH], whole[84:, middle + REACH:] = 0, 0

    return Image.fromarray(whole[:TOWER_ROWS]), middle


def slope(scene):
    """The hill's own flank between the walls: boulders and scrub, climbing to the right."""
    for seed, across, x, foot, flip in (('tower-mid-b', 380, -10, 214, True), ('tower-mid', 420, 70, 204, False),
                                        ('tower-mid-b', 430, 190, 200, True), ('tower-mid', 440, 330, 166, False)):
        stand(scene, bare_hill(across, seed, flip), x, foot)


def hillside(crowned=True):
    """The whole of it, in full colour: slope, then from the farthest terrace to the nearest its wood and its wall; the
    tower on it, or not."""
    rng = random.Random(5)
    scene = canvas(WIDE)
    slope(scene)
    for (left, right, heights, seed), trees in reversed(list(zip(WALLS, WOOD))):
        for name, across, x, foot, flip in trees:
            stand(scene, piece(name, across), x, foot, flip)
        if seed == 62 and crowned:
            tower, middle = tower_alone()
            stand(scene, tower, MIDDLE - middle, PLINTH)
        laid(scene, terrace(left, right, heights, seed))
        grassed(scene, ((left, heights[1][0] - 2, GROUND - heights[0][1]), (heights[-1][0] + 8, right, GROUND - heights[-1][1])), grass_strip(180), rng, over=1)
    vines(scene, [(86, 164, 12), (132, 162, 9), (176, 140, 16), (214, 140, 10), (286, 122, 14), (352, 122, 18), (394, 122, 11), (446, 92, 20)], rng)

    return scene


def gilded(picture, share, wide=2):
    """Gold on what faces the left, where the sun comes through: the first `wide` solid pixels of a row."""
    pixels = rgba(picture)
    solid = pixels[..., 3] > 0
    edge = np.zeros_like(solid)
    for by in range(1, wide + 1):
        edge |= solid & ~np.roll(solid, by, axis=1)
    pixels[edge, :3] += (np.array(GOLD[-1]) - pixels[edge, :3]) * share

    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))


def far(picture):
    """Pale while the rain lasts, its foot in mist."""
    return hazed(graded(picture, (1.0, 1, 1), 0.62), AIR, 0.52, 0.7, (90, 180))


def sunlit(picture):
    """Once the cloud has torn over the gate: pale gold all through, its darks lifted into the light air, so that it stays
    far behind the gate's own brick and timber; full gold on its left edge."""
    return gilded(hazed(graded(picture, (1.1, 1.0, 0.84), 0.6), LIT_AIR, 0.42, 0.6, (90, 180)), 0.7)


def hill_alone():
    """0.3, once: the hill without its tower, which is a picture of its own so that the cloud can take it."""
    return fewer_colours(far(hillside(False)), 64)


def hill_lit():
    return fewer_colours(sunlit(hillside(False)), 80)


# the columns of the hill's picture its tower and the trees beside it take
SPIRE = (240, 362)


def spire(look, colours):
    """What the hill has with its tower and has not without it, cut to its own columns; laid over the hill it stands in
    the grass that grows before it."""
    whole, bare = hillside(), hillside(False)
    differs = (np.asarray(whole) != np.asarray(bare)).any(-1)
    pixels = np.asarray(fewer_colours(look(whole), colours)).copy()
    pixels[~differs] = 0

    return Image.fromarray(pixels[:, SPIRE[0]:SPIRE[1]])


def tower():
    return spire(far, 48)


def tower_lit():
    return spire(sunlit, 56)
