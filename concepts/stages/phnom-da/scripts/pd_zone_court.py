"""The Tower's Court, zone 7: what stands in the water behind the causeway, and the small things of
the court. `~/flux3-env/bin/python pd_zone_court.py [part ...]` writes to assets/backdrops/phnom-da/;
one pixel of a picture is one of the game, and a rerun gives the same bytes."""
import random
import sys

import numpy as np
from PIL import Image

import pd_zone_court_guards
from pd_art import graded, save
from pd_hill_court import GOLD_AIR, SLATE_AIR, lit_left
from pd_hill_kit import canvas, fewer_colours, hazed, indexed, picture_of, rgba, stand
from pd_hill_pieces import piece
from pd_hill_stone import tops_of
from pd_zone_court_arch import arches
from pd_zone_court_bay import bays
from pd_zone_court_birds import ducks
from pd_zone_court_clouds import clouds
from pd_zone_court_current import current
from pd_zone_court_deep import cloud_tops
from pd_zone_court_dusk import road_dusk
from pd_zone_court_far import court_far, court_sky
from pd_zone_court_front import fronts
from pd_zone_court_kerb import marks
from pd_zone_court_props import props
from pd_zone_court_rim import rim
from pd_zone_court_shears import shears
from pd_zone_court_sky import dawn
from pd_zone_court_niche import niches
from pd_zone_court_flood import flood_pieces
from pd_zone_court_flotsam import flotsam
from pd_zone_court_loot import loose_corners
from pd_zone_court_lotus import lotus
from pd_zone_court_terrace import terrace
from pd_zone_court_piers import picture_in_water
from pd_zone_court_water import mirrors
from pd_zone_court_works import works

# screen column 0 of the court is this column of the near layer
LEFT = 160


def at(x):
    return x + LEFT


# [piece, how wide, court offset, its foot, turned round]: the tree bends in the wind, the rocks not;
# at the right nothing but sky and water stands behind the tower
ROCKS = (('egg-rocks', 260, -52, 130, True),)
TREES = (('frangipani', 190, -13, 127, False),)
# the terrace's red, dulled by the air between
DUSTY = (0.8, 0.92, 0.86)
# the row its terrace goes under water on, and how many rows of brick over that are wet
SHORE, WET = 154, 5


def stood(scene, things):
    for name, across, x, foot, flip in things:
        stand(scene, piece(name, across), at(x), foot, flip)

    return scene


def in_the_light(scene):
    warm = graded(picture_of(rgba(scene)), (1.0, 0.92, 0.86), 0.9)

    return lit_left(hazed(warm, SLATE_AIR, 0.14))


def near(width=560):
    """0.3. The hilltop's edge: an old laterite terrace, falling in steps into the water, reeds along
    its foot, and then nothing but water behind the fight."""
    ends = at(38)
    benches = ((0, at(20), 127), (at(20), at(27), 133), (at(27), at(33), 139), (at(33), ends, 146))
    scene = stood(graded(terrace(width, benches, tops_of(benches, width)), DUSTY), ROCKS)

    pixels = rgba(hazed(in_the_light(scene), GOLD_AIR, 0.3))
    pixels[SHORE:] = 0
    wet = pixels[SHORE - WET:SHORE]
    wet[..., :3] *= np.linspace(0.86, 0.55, WET)[:, None, None]
    rng = random.Random(12)
    reeds(pixels, (at(-10), ends + 5), SHORE, rng)
    picture_in_water(pixels, SHORE, SHORE + 20, ((0, ends + 1),), 31)

    return fewer_colours(picture_of(pixels), 112)


REED = ((52, 62, 40), (88, 98, 52), (138, 140, 74), (214, 186, 108))


def reeds(pixels, span, line, rng):
    """Reeds in uneven clumps along a shore, each blade its own length and lean, thicker to the land's end."""
    x = span[0]
    while x < span[1]:
        for blade in range(rng.randint(3, 7)):
            root, tall, lean = x + blade, rng.randint(4, 11), rng.choice((-0.25, -0.1, 0, 0.12, 0.3))
            for up in range(tall):
                column = min(pixels.shape[1] - 1, round(root + lean * up))
                tone = REED[3 if up == tall - 1 and lean <= 0 else min(2, up * 3 // tall)]
                pixels[line - 1 - up, column] = (*tone, 255)
        x += rng.randint(7, 13)


# the crown against the sun: its leaves nearly a silhouette, the gold along whatever faces the light
LEAF_SHADE, LEAVES_DOWN, SUN_EDGE = (44, 52, 50), 0.64, (250, 204, 118)


def against_the_sun(scene):
    """The sun is behind it: all but its blossoms goes into the shade, and only its left edges and its
    top are lit."""
    pixels = rgba(scene)
    solid = pixels[..., 3] > 0
    blossom = solid & (pixels[..., 0] > 168) & (pixels[..., 2] > 96)
    pixels[solid & ~blossom, :3] += (np.array(LEAF_SHADE) - pixels[solid & ~blossom, :3]) * LEAVES_DOWN
    open_left = ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    open_above = ~np.pad(solid, ((1, 0), (0, 0)))[:-1]
    for edge, share in ((open_above & ~open_left, 0.4), (open_left, 0.8)):
        spot = solid & edge & ~blossom
        pixels[spot, :3] += (np.array(SUN_EDGE) - pixels[spot, :3]) * share

    return picture_of(pixels)


def near_trees(width=560):
    """0.3. Its frangipani, against the light."""
    warm = graded(picture_of(rgba(stood(canvas(width), TREES))), (1.0, 0.92, 0.86), 0.9)

    return fewer_colours(against_the_sun(hazed(warm, SLATE_AIR, 0.14)), 64)


PEDESTALS = {'empty': 194, 'twin': 254}


def guards(width=560):
    """1. The two pedestals in the water beside the tower's stair: the guardian who stayed, and the
    one that is empty."""
    return pd_zone_court_guards.guards(width, LEFT, PEDESTALS)


# the rows of the pedestals' picture in the water, which the ripples move
RIPPLED = slice(142, 147)


def standing_and_mirrored():
    whole = np.asarray(guards())
    stands, lies = whole.copy(), np.zeros_like(whole)
    stands[RIPPLED], lies[RIPPLED] = 0, whole[RIPPLED]

    return [save(indexed(Image.fromarray(part)), f'court-guards{name}.png') for part, name in ((stands, ''), (lies, '-water'))]


def dress():
    """What the zone's `dress` names (src/data/backdrops/phnom-da-dress-court.js)."""
    found = {**arches(), **bays(), **props(), **works(), **niches(), **lotus(), **flotsam(), **current(), **shears(), **marks(),
             **ducks(), **flood_pieces()}

    return [save(small(picture), f'dress/{name}.png') for name, picture in found.items()]


def small(picture):
    """In a palette, unless it has a soft shade under it, which a palette would make solid."""
    soft = set(np.unique(np.asarray(picture)[..., 3])) - {0, 255}

    return picture if soft else indexed(picture)


PARTS = {'sky': lambda: save(indexed(court_sky()), 'court-sky.png'),
         'clouds': lambda: save(indexed(clouds()), 'court-clouds.png'),
         'far': lambda: [save(indexed(picture()), f'court-{name}.png')
                         for name, picture in (('far', court_far), ('cloud-tops', cloud_tops), ('rim', rim))],
         'dawn': lambda: save(indexed(dawn()), 'court-dawn.png'),
         'front': lambda: [save(indexed(picture), f'court-front-{name}.png') for name, picture in fronts().items()],
         'near': lambda: [save(indexed(near()), 'court-near.png'), save(indexed(near_trees()), 'court-near-trees.png')],
         'guards': standing_and_mirrored,
         'dress': dress,
         'sail': lambda: [save(indexed(picture), f'fx/{name}.png') for name, picture in loose_corners().items()],
         'dusk': lambda: save(indexed(road_dusk()), 'fx/court-road-dusk.png'),
         'mirror': lambda: [save(picture, f'fx/{name}.png') for name, picture in mirrors().items()]}

if __name__ == '__main__':
    for part in sys.argv[1:] or PARTS:
        print(part, PARTS[part]() and 'done')
