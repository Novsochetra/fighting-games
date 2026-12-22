"""The rope ferry of the old canal with a thatch roof over its fore half, a deck of its own 40 over
the planks; the lamp's warmth on the
post, the rail and the planks round it; the landings' rope posts lashed in a few slanting turns, not
barred, and a see-through curl of water at a raiders' bow (`pd_zone_canal_landings.py`). Written beside
the crossings' own.

    ~/flux3-env/bin/python pd_zone_canal_ferry.py
"""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS, GAME, PIECES
from pd_zone_canal_boats import canal_boats
from pd_zone_canal_foundering import founderings
from pd_zone_canal_glow import far_side, in_lamplight, west_lit
from pd_zone_canal_landings import POSTS_LASHED, lashed_stage, spray
from pd_zone_canal_cargo import cargo
from pd_zone_canal_dusk import in_the_storm
from pd_zone_canal_raft_open import rafts
from pd_zone_canal_roofs import mooring_frame, near_shelter
from pd_zone_canal_sampan import sampans
from pd_zone_canal_thatch import thatch
from pd_zone_canal_wet import broken
from pd_zone_canal_wind import ferry_hem, ferry_swings, pools, stage_swings

BOATS = GAME / 'sprites/boats'
LAKE = GAME / 'sprites/lake'
DECK = 58
WALK = DECK - 40
# the roof's first column on the ferry's picture
ROOF_LEFT = 66
CARGO_LEFT = 8
POSTS = (71, 114)
CANE = [(110, 74, 42), (189, 129, 67), (231, 188, 110), (251, 218, 137)]
LASH = (121, 99, 68)
LAMP = (54, 21)
# the ferry's own gold straw
STRAW = [(82, 53, 40), (124, 88, 54), (172, 134, 80), (206, 170, 106), (238, 208, 146)]
# a column where the water shows between her hulls, and its two tones there
BETWEEN_HULLS = 56
UNDER = [(44, 50, 48), (88, 98, 88)]
# how wide the roof is with its hem, and how tall
ROOF = (58, 15)


def canopy():
    """The thatch over the fore half: a ridge cane to walk on and long uneven straw, its hem ragged."""
    pixels = np.zeros((ROOF[1] + 6, ROOF[0], 4), np.uint8)
    thatch(pixels, (3, 0), (ROOF[0] - 6, ROOF[1] - 2), STRAW, 7, [(9, 5), (17, 4), (34, 5), (44, 4)])

    return pixels


def post(pixels, column, top):
    """A bamboo post from under the thatch to the planks, a node every 9 and a lashing at its head."""
    for row in range(top, DECK):
        node = (row - top) % 9 == 4
        pixels[row, column] = (*CANE[2 if node else 1], 255)
        pixels[row, column + 1] = (*CANE[3 if node else 0], 255)
        pixels[row, column + 2] = (*CANE[0], 255)

    for row in (top, top + 2):
        pixels[row, column - 1:column + 4] = (*LASH, 255)


def shade_under(pixels, left, right):
    """The roof's shade on the planks and the rail under it."""
    for row in range(WALK + 14, DECK + 3):
        for column in range(left, right):
            if pixels[row, column, 3]:
                pixels[row, column, :3] = (pixels[row, column, :3] * 0.82).astype(np.uint8)


def lamplit(pixels):
    """The lamp's pool on the planks, the mast, the sacks and the canopy's near end; the mast's lee, the
    canopy's far end and its last post are a step cooler."""
    for box in ((62, 24, 67, DECK), (98, WALK - 2, 124, WALK + 16), (112, WALK + 10, 118, DECK)):
        far_side(pixels, box)

    in_lamplight(pixels, LAMP, 46, 0.56, DECK + 5)


def load(pixels, sacks):
    """The sacks stand on the after deck, before its rail."""
    solid = sacks[..., 3] > 0
    top, right = DECK - sacks.shape[0], CARGO_LEFT + sacks.shape[1]
    pixels[top:DECK, CARGO_LEFT:right][solid] = sacks[solid]


def shade_between_hulls(pixels):
    """The deck's shade on the water between the two hulls, broken by what light comes in under it."""
    solid = pixels[..., 3] > 0
    from_row = next(row for row in range(DECK + 3, len(pixels)) if not solid[row, BETWEEN_HULLS])
    for row in range(from_row, len(pixels)):
        hulls = np.flatnonzero(solid[row])
        if not len(hulls):
            break

        for column in np.flatnonzero(~solid[row, hulls[0]:hulls[-1]]) + hulls[0]:
            lit = row > from_row + 2 and broken(column + row * 17, 30 + row)
            pixels[row, column] = (*UNDER[1 if lit else 0], 150 if lit else 205)


def roofed_ferry():
    ferry = np.array(Image.open(PIECES / 'boats/pd-ferry.png').convert('RGBA'))
    roof = canopy()
    shade_under(ferry, ROOF_LEFT + 2, ROOF_LEFT + roof.shape[1] - 2)
    for column in POSTS:
        post(ferry, column, WALK + 10)

    top = WALK
    covered = roof[..., 3] > 0
    ferry[top:top + roof.shape[0], ROOF_LEFT:ROOF_LEFT + roof.shape[1]][covered] = roof[covered]
    load(ferry, np.array(cargo()))
    west_lit(ferry, 0.34, (0, 0, ferry.shape[1], DECK))
    lamplit(ferry)
    shade_between_hulls(ferry)

    return Image.fromarray(ferry)


def made():
    """Every picture this writes: the ferry and the near stage with their lamps and the ferry's
    fringe apart, which the wind swings (`pd_zone_canal_wind.py`), and the raiders' boats."""
    ferry = roofed_ferry()
    dusk = in_the_storm(ferry, LAMP)
    stages = {LAKE / f'{name}-lashed.png': lashed_stage(name) for name in POSTS_LASHED}
    near = stages[LAKE / 'pd-stage-near-lashed.png']
    shelter, hems = near_shelter()
    swings = {**ferry_swings(ferry), **ferry_hem(dusk), **stage_swings(near), **hems, **pools()}

    boats = {**canal_boats(), **sampans(), **rafts()}
    decks = {'pdCanalShelter': shelter, 'pdMooringFrame': mooring_frame()}

    return {**{BACKDROPS / f'decks/{name}.png': deck for name, deck in decks.items()},
            BOATS / 'pd-ferry-roofed.png': ferry, BOATS / 'pd-ferry-dusk.png': dusk, LAKE / 'pd-spray-curl.png': spray(), **stages,
            **{BACKDROPS / f'{name}.png': frame for name, frame in swings.items()}, **boats,
            **founderings(boats)}


if __name__ == '__main__':
    for path, picture in made().items():
        picture.save(path)
        print(path.name, picture.size)
