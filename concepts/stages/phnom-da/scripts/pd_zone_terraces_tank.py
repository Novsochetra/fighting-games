"""The hill's own tank, seen through the Brick Terraces' vaults: still green-silver water with lotus on it, and on
its far side a kerb of brick under stone, stepped and mended, with a ruin of the old arcade on it. Past the kerb the
hill falls away: only the crowns of its wood come up over it, out of the mist."""
import random

import numpy as np
from PIL import Image

from pd_art import graded
from pd_hill_kit import HEIGHT, canvas, fewer_colours, hazed, stand
from pd_hill_pieces import piece
from pd_hill_water import water
from pd_kit_matter import noise
from pd_kit_terrace import MOSS, PAVING
from pd_zone_terraces_openings import broken
from pd_zone_terraces_wall import GROUND, Wall, small_matter
from pd_zone_terraces_weather import moss, stains

# the row the kerb's foot goes into the water at, and the rise of its top at each step along it
LINE = 187
KERB = [(0, 24), (150, 21), (206, 24), (470, 28), (560, 24), (690, 20), (760, 24)]
SILVER = [(208, 219, 202), (192, 206, 188), (174, 191, 173), (156, 175, 156), (138, 158, 140), (122, 142, 124)]
GLINT, SHINE = (232, 236, 214), (246, 232, 186)
NEAR_AIR = (168, 184, 176)

# where a stretch of the kerb has gone down into the tank, seen through the vaults under the gate: how high it still
# stands along it, and the coping stones that lie at its foot: [left, how wide, rise of its top]
FALLEN = ((522, 40), (532, 19), (541, 12), (550, 6), (560, 3), (574, 4), (583, 9), (592, 17), (601, 40))
STONES = ((553, 9, 4), (567, 12, 5), (581, 7, 3))


def fallen(wall):
    """Course by course down to the water and up again, brick ends showing, its coping in the shallows."""
    line = np.interp(wall.x, *zip(*FALLEN), left=40, right=40)
    broken(wall, GROUND - wall.row > line, 0.5)
    for left, wide, rise in STONES:
        stone = (wall.x >= left) & (wall.x < left + wide) & (wall.row >= GROUND - rise) & (wall.row < GROUND - rise + 5)
        wall.solid |= stone
        wall.lay(stone, 5.0 - (wall.row - GROUND + rise) * 0.8 - (wall.x == left + wide - 1) * 1.5, PAVING)


def kerb(width):
    """Small brick, a coping of long stones with moss in their joints, green to a hand over the water."""
    wall = Wall(0, width, KERB, foot=GROUND - LINE - 6, seed=41, matter=small_matter(41))
    ends = np.cumsum(np.random.default_rng(8).integers(15, 27, width // 15))
    stone = np.searchsorted(ends, wall.x, 'right')
    own = np.random.default_rng(9).normal(0, 0.45, stone.max() + 1)[stone]
    coping = wall.solid & (wall.under < 5)
    tones = np.where(wall.under == 0, 5.4, 4.2 - wall.under * 0.45) + own
    wall.lay(coping, np.where(np.isin(wall.x, ends) & (wall.under > 0), 1.2, tones), PAVING)
    wall.darken(wall.solid & (wall.under >= 5) & (wall.under < 8), 0.45)
    green = noise((width, 64), (13, 6), 23)[:wall.height] + np.clip((wall.row - LINE + 9) / 9, 0, 1) * 0.9
    wall.lay(wall.solid & (wall.under > 4) & (green > 0.72), 1.6 + (green < 0.86), MOSS, 0.75)
    moss(wall, [(at, rise, 5, 7) for at, rise in ((34, 24), (118, 24), (187, 21), (262, 24), (330, 24), (508, 28), (655, 24), (720, 20), (812, 24))])
    stains(wall, [(300, 19, 9, 18), (484, 23, 11, 20), (640, 19, 8, 16)])
    fallen(wall)

    return wall


# leaves of lotus that lie on the water, and what stands among them: [middle, row, how many, buds]
LOTUS = ((70, 199, 5, 1), (176, 194, 4, 2), (252, 203, 6, 1), (366, 196, 5, 2), (470, 201, 6, 1), (560, 195, 4, 1), (668, 200, 5, 2), (788, 197, 5, 1))
PAD = ((86, 116, 78), (112, 144, 92), (150, 176, 116))
BUD = ((186, 120, 116), (232, 178, 166), (250, 226, 210))


def lotus(pixels):
    """Pads seen flat from the side, each a thin lens lit along its top, and a few buds on short stalks."""
    chance = random.Random(12)
    for middle, row, count, buds in LOTUS:
        for i in range(count):
            half, x = chance.randint(3, 6), middle + (i - count // 2) * 9 + chance.randint(-3, 3)
            low = row + chance.randint(-2, 3)
            pixels[low, x - half:x + half + 1] = (*PAD[2 if chance.random() < 0.6 else 1], 255)
            pixels[low + 1, x - half + 1:x + half] = (*PAD[0], 255)
            if i < buds:
                pixels[low - 4:low, x] = (*PAD[0], 255)
                pixels[low - 6:low - 3, x - 1:x + 2] = (*BUD[1], 255)
                pixels[low - 7, x], pixels[low - 4, x + 1], pixels[low - 6, x - 1] = (*BUD[2], 255), (*BUD[0], 255), (*BUD[2], 255)


def mirrored(pixels, wall):
    """The kerb in its own water: dark level strokes that thin out toward us."""
    chance = random.Random(3)
    tone = wall.rgb[wall.row[:, 0] == LINE - 8].mean((0, 1)) if (wall.row[:, 0] == LINE - 8).any() else np.array((120, 100, 80))
    for row in range(LINE, LINE + 14):
        near, x = (row - LINE) / 14, 0
        while x < pixels.shape[1]:
            run = chance.randint(8, 30)
            if chance.random() > near * 1.1:
                here = pixels[row, x:x + run, :3].astype(float)
                pixels[row, x:x + run, :3] = here + (tone * (0.8, 0.95, 0.8) - here) * (0.5 - near * 0.35)
            x += run + chance.randint(1, 4)


def tank(width=900):
    """0.45, its lower half: water from the kerb's foot to the picture's, and the kerb."""
    rng = random.Random(31)
    glints = [(GLINT, 90, (LINE + 3, 214), (0, width)), (SHINE, 50, (LINE + 2, 212), (480, width))]
    pixels = np.asarray(water(width, LINE, SILVER, rng, glints)).copy()
    wall = kerb(width)
    mirrored(pixels, wall)
    lotus(pixels)
    scene = Image.fromarray(pixels)
    brick = hazed(graded(wall.picture(), (0.94, 0.98, 0.96), 0.66), NEAR_AIR, 0.26, 0.4, (0, 30))
    scene.alpha_composite(brick.crop((0, 0, width, LINE - wall.top)), (0, wall.top))

    return scene


CROWN_AIR = (190, 203, 192)
# the wood on the slope under the kerb, only its crowns over it: [name, how wide its painting, left, foot, turned over, how much air]
CROWNS = (('palm', 230, 20, 232, False, 0.5), ('frangipani', 230, 44, 214, False, 0.44), ('shrine-tree', 260, 118, 226, True, 0.5),
          ('bamboo', 230, 150, 226, False, 0.52), ('palm', 250, 196, 226, True, 0.44), ('frangipani', 250, 214, 218, True, 0.42),
          ('fig', 240, 290, 226, False, 0.46), ('palm', 210, 352, 226, False, 0.5), ('bamboo', 230, 372, 232, True, 0.5))


def treetops(width=520):
    """0.36. They stand out of the mist by turns, the nearer ones in more of their own green."""
    scene = canvas(width)
    for name, across, x, foot, flip, air in CROWNS:
        tree = hazed(graded(piece(name, across), (0.96, 1.0, 0.98), 0.56), CROWN_AIR, air, min(air + 0.36, 0.9), (112, 176))
        whole = canvas(tree.width, max(foot, HEIGHT))
        stand(whole, tree, 0, foot, flip)
        scene.alpha_composite(whole.crop((0, 0, tree.width, HEIGHT)), (x, 0))

    return fewer_colours(scene, 64)
