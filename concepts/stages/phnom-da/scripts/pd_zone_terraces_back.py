"""What is seen past the Brick Terraces and through their vaults: the hill's tank with a ruin of an older arcade on its
far kerb, the wood below it, the plain, the tower up the hill, and the sun that comes down on all of it."""
import random

import numpy as np
from PIL import Image

import pd_hill_terraces
from pd_art import graded
from pd_hill_kit import BAYER, canvas, fewer_colours, hazed, stand, toned, without_specks
from pd_hill_pieces import piece
from pd_hill_stone import grass_strip, grassed, vines
from pd_kit_matter import noise
from pd_zone_terraces_blind import in_shaft
from pd_zone_terraces_far import plain, slate_sky
from pd_zone_terraces_front import bare_trunk
from pd_zone_terraces_openings import broken, vault
from pd_zone_terraces_tank import tank, treetops
from pd_zone_terraces_tower import hill_alone, hill_lit, tower, tower_lit
from pd_zone_terraces_wall import GOLD, GROUND, Wall, shifted, small_matter
from pd_zone_terraces_weather import wet

NEAR_AIR = (170, 184, 182)
TREE_AIR = (176, 192, 184)


def arcade(left, right, heights, vaults, seed, gone=()):
    """A stretch of the old arcade: small bricks, small vaults, one here and there fallen in."""
    wall = Wall(left, right, heights, foot=-32, seed=seed, matter=small_matter(seed))
    for middle, wide, spring, crown in vaults:
        vault(wall, middle, wide, spring, crown, ring=4, order=3, gold=0.35)
    for middle, half, top, foot in gone:
        across, up = np.abs(wall.x - middle) / half, (GROUND - wall.row - foot) / (top - foot)
        broken(wall, across ** 2.2 + np.abs(up) ** 2.2 < 1, 0.45)
    wet(wall, 2)
    top = wall.solid & (wall.under >= 0) & (wall.under < 2)
    wall.lay(top, np.where(wall.under == 0, 4.9, 4.2), np.array([(94, 90, 72)] * 3 + [(140, 132, 110), (176, 166, 140), (210, 200, 170)], float))
    wall.lay(wall.solid & ~shifted(wall.solid, (0, 1)), np.full(wall.solid.shape, 5.6), np.array([(150, 90, 60)] * 5 + [(224, 170, 110)], float), 0.7)

    return wall


def lay_wall(scene, wall):
    picture = without_specks(wall.picture(), 90)
    top = wall.top
    scene.alpha_composite(picture.crop((0, max(-top, 0), picture.width, min(picture.height, scene.height - top))),
                          (wall.left, max(top, 0)))


def upper_storey(left, right):
    """What is left of the arcade's second storey: two windows open to the sky, its top gone in steps."""
    wall = Wall(left, right, [(-99, 110)], foot=50, seed=46, matter=small_matter(46))
    line = np.interp(wall.x, np.linspace(left, right, 7), (62, 84, 104, 106, 92, 84, 60))
    line = line + noise((192, 16), (10, 8), 21)[0][:wall.width][None] * 7
    vault(wall, left + 32, 22, 70, 86, ring=4, order=3, gold=0.45)
    vault(wall, left + 66, 22, 70, 86, ring=4, order=3, gold=0.45)
    broken(wall, GROUND - wall.row > line, 0.5)
    wall.solid &= wall.row < GROUND - 54
    lit = wall.solid & ~shifted(wall.solid, (0, 1))
    wall.lay(lit, np.full(lit.shape, 2.4), GOLD, 0.55)

    return wall


def near(width=900):
    """0.45. The hill's own tank with its far kerb, and on the kerb what is left of the old arcade, a piece of its second
    storey still on it."""
    rng = random.Random(31)
    ruin = canvas(width)
    runs = (
        upper_storey(312, 412),
        arcade(312, 446, [(0, 56)], ((340, 34, 12, 42), (382, 34, 12, 42), (424, 30, 12, 42)), 42, ((448, 17, 80, 20),)),
    )
    for wall in runs:
        lay_wall(ruin, wall)
    ruin = hazed(graded(ruin, (0.94, 0.96, 0.96), 0.72), NEAR_AIR, 0.3, 0.36, (100, 170))
    grown = canvas(width)
    grassed(grown, ((312, 436, 128),), grass_strip(), rng, over=2)
    ruin.alpha_composite(hazed(graded(grown, (1.02, 1.02, 0.96), 0.8), NEAR_AIR, 0.2))
    vines(ruin, [(322, 132, 16), (360, 132, 9), (404, 132, 20), (430, 134, 12), (330, 100, 14), (398, 98, 18)], rng)
    ruin.alpha_composite(tank(width))

    return fewer_colours(ruin, 160)


def near_trees(width=900):
    """0.45, over `near`: what grows behind the kerb, a layer of its own so that the wind can bend it. All of it stands
    back in the rain's air, its darks lifted and its greens greyed: the one tree in full colour is the frangipani on
    the road's own plane."""
    scene = canvas(width)
    tree = graded(bare_trunk(piece('krama-tree-b', 270)), (0.98, 0.98, 1.0), 0.5)
    stand(scene, hazed(tree, TREE_AIR, 0.5), 206, 164)

    return fewer_colours(scene, 64)


def front(width=1700):
    """1.3. Nearly silhouettes, low at the foot, in the rests between fights: ferns the wind bends."""
    scene = canvas(width)
    for name, across, x, foot, flip in (('court-reeds', 330, 108, 224, False), ('front-fern', 250, 20, 238, False), ('front-leaves', 250, 318, 236, False),
                                        ('front-fern', 210, 640, 236, True), ('front-fern', 300, 1010, 244, True),
                                        ('front-leaves', 230, 1330, 236, True), ('front-fern', 260, 1560, 238, False)):
        stand(scene, toned(piece(name, across), pd_hill_terraces.SHADOW), x, foot, flip)

    return fewer_colours(scene, 56)


BEAMS = ((-0.03, 0.035, 0.5), (0.085, 0.06, 1.0), (0.21, 0.022, 0.6), (0.29, 0.04, 0.42))


def long_shaft(width=372, height=196):
    """The one long shaft of gold at the terraces' end, light on black to be added: four beams out of one tear
    in the cloud, the second the strongest, thinning as they go down to the right."""
    rows, columns = np.mgrid[0:height, 0:width].astype(float)
    along = np.hypot(columns + 40, rows + 30)
    turn = np.arctan2(rows + 30, columns + 40) - 0.38
    light = np.zeros((height, width))
    for middle, half, strong in BEAMS:
        light += strong * np.exp(-((turn - middle) / half) ** 2 * 1.6)
    light *= np.clip(1.1 - along / 560, 0, 1) * np.clip((along - 48) / 40, 0, 1)
    light *= 1 + 0.08 * np.sin(turn * 130)
    steps = np.floor(light * 16 + np.tile(BAYER, (height // 4 + 1, width // 4 + 1))[:height, :width] * 0.7) / 16
    out = np.dstack([np.clip(steps, 0, 1)[..., None] * np.array((168, 122, 58)), np.where(steps > 0, 255, 0)])

    return Image.fromarray(out.round().astype(np.uint8))


DOOR_TOP = 40


def door_shaft(width=152, height=140):
    """The first gold: one shaft out of the gap in the cloud over the blind door, faint in the open air, on past
    the band of light painted on the door to the rain that lies before it. Light on black, in flat steps."""
    rows, columns = np.mgrid[0:height, 0:width].astype(float)
    falls = in_shaft(rows - DOOR_TOP, columns - 71)
    down = np.clip(0.62 + rows / 150, 0, 1) * np.clip((height - rows) / 6, 0, 1)
    # the raiders stand before the door's foot: it stays in shade, so that they are seen against it
    down *= np.interp(rows, (DOOR_TOP + 61, DOOR_TOP + 70), (1, 0.15))
    steps = np.floor(falls * down * 9 + 0.4) / 9
    out = np.dstack([steps[..., None] * np.array((74, 56, 28)), np.where(steps > 0, 255, 0)])

    return Image.fromarray(out.round().astype(np.uint8))


BACKS = {'long-shaft': long_shaft, 'door-shaft': door_shaft}
BACKS |= {'sky-slate': slate_sky, 'plain': plain, 'treetops': treetops, 'hill': hill_alone, 'hill-lit': hill_lit, 'tower': tower, 'near': near, 'front': front}
BACKS |= {'tower-lit': tower_lit, 'near-trees': near_trees}
