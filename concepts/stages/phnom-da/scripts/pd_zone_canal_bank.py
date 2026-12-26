"""The far bank of the old canal, at 0.2: trees and drowned rice, then the village, low where the
tower's hill stands over it. Its lamps are dark in the layer; each is a strip of its own."""
import numpy as np
from PIL import Image

from pd_back_water_canal import (AIR, BOARDS, SKYLIGHT, TOWER, WATER, across_canal,
                                 openings_of, rainy_bank)
from pd_back_water_fields import tones
from pd_back_water_kit import aired, few_colours, picture_of, ramped
from pd_back_water_land import blank, glints, paddy, stood
from pd_back_water_lit import dugout, jetty
from pd_back_water_pieces import thing
from pd_back_water_tower import with_tower
from pd_zone_canal_courses import coursed
from pd_zone_canal_hill import WOOD as HILL_WOOD
from pd_zone_canal_hill import wooded_hill
from pd_zone_canal_knoll import undercut
from pd_zone_canal_shores import breached, low_shore, slumped, sunk_boat
from pd_zone_canal_windows import with_its_light

WIDTH = 728
LINE = 164

# house: across, column, foot row, which of its openings has a lamp in it
HOUSES = {
    'low-small': (46, 272, 151, {'small': 1}),
    'low-thatch': (82, 352, 158, {'thatch-a': 1, 'thatch-b': 3}),
    'low-red': (60, 562, 158, {'red': 0}),
    'gable': (48, 628, 158, {'gable-a': 0, 'gable-b': 1}),
}
# the inlet's boat shed, and the pole of the lantern at its mouth
SHED = (434, 163)
SHED_TONES = tones('3f4d50', '56635f', '6d7a70', '87917f', 'a1a88e')
# on the head of the low mud past the boat shed, no darker than the shed: it stands in the middle of the gate's arch
JETTY_LAMP = 448
POLE = tones('46565a', '56676a', '6c7d7c')
LAMPS = ['small', 'thatch-a', 'thatch-b', 'jetty', 'red', 'gable-a', 'gable-b']

TREES = [('tree', 62, 100, 156), ('raintree', 78, 163, 143), ('tree', 24, 446, 157), ('tree', 52, 672, 155)]
# those that bend in the storm's wind, on a layer of their own behind the bank's (`bank_sway`)
SLENDER = [('palms', 50, -8, 155), ('bamboo', 46, 34, 156), ('coconuts', 44, 252, 152), ('bamboo', 40, 322, 156),
           ('palms', 40, 374, 155), ('coconuts', 40, 540, 152), ('coconuts', 46, 602, 153)]
# between its three broken banks the shore is low mud, and it runs back once past the thatch house
KNOLL, DIKE, SLIDE, BOAT = 146, 266, 466, 540
SHORES = [(undercut, KNOLL), (breached, DIKE), (slumped, SLIDE), (sunk_boat, BOAT),
          (lambda: low_shore(150, 5, 3), 0), (lambda: low_shore(54, 6, 6), 380), (lambda: low_shore(40, 4, 9), 428),
          (lambda: rainy_bank(158, 7, 34), 566)]
REEDS = [(17, 8), (15, 106), (17, 254), (15, 384), (17, 414), (15, 456), (18, 584), (15, 700)]
CANE = tones('474f4c', '6b7166', '8d927f', 'b0b396')


def house(name, lamps):
    across, column, foot, openings = HOUSES[name]
    found = openings_of(name, across)
    picture = coursed(name, across_canal(name, across, 0.2))
    for lamp, which in openings.items():
        picture = with_its_light(picture, lamp, found[which], lamp in lamps)

    return picture, column, foot


def lantern(is_lit):
    """A pole on the bank with a small lamp hung from it."""
    pixels = np.zeros((26, 12, 4), np.uint8)
    pixels[3:, 2:4] = (*POLE[0], 255)
    pixels[3:, 2] = (*POLE[2], 255)
    pixels[4, 1:9] = (*POLE[1], 255)
    pixels[5, 8] = (*POLE[0], 255)
    if is_lit:
        glow = [(0.5, 5.2), (0.3, 3.6)]
        ys, xs = np.mgrid[0:26, 0:12]
        away = np.hypot(xs - 8, ys - 8)
        for strength, reach in glow:
            spot = (away < reach) & (pixels[..., 3] == 0)
            pixels[spot] = (255, 176, 88, round(150 * strength))

    pixels[6:11, 7:10] = (*((252, 224, 150) if is_lit else CANE[0]), 255)
    pixels[6, 7:10] = pixels[10, 7:10] = (*CANE[0], 255)

    return picture_of(pixels)


def boat_shed():
    """The painted boat shed, its left half and that half turned round, so its roof is seen flat from
    the side and never round its corner."""
    whole = ramped(across_canal('shed', 40, 0.16), SHED_TONES)
    half = whole.crop((0, 0, 17, whole.height))
    shed = blank(34, whole.height)
    shed.paste(half, (0, 0))
    shed.paste(half.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (17, 0))

    return shed


# the storm between the tower and the eye, the most of it round the tower: the warm things then are the lamps
SLATE = (82, 99, 109)
TOWER_AIR = (126, 148, 156)


def hill_nearer():
    """The tower's hill as it stands later in the crossing, an eighth larger, on the foot of
    `canal-far`'s own, which it comes up over while the rain front hides the change."""
    layer = blank(520)
    hill = aired(aired(wooded_hill(140, TOWER, 52), AIR, 0.0, 0.1), SLATE, 0.3, 0.06)
    grove = [(ramped(thing(name, across), HILL_WOOD), x, foot)
             for name, across, x, foot in (('tree', 28, 300, 146), ('bamboo', 20, 326, 147),
                                           ('tree', 22, 416, 147), ('raintree', 33, 428, 146))]

    layer = few_colours(stood(layer, [(hill, 304, 146), *grove], 146, WATER, 24, 0.55), 40)

    return with_tower(layer, 'large', (344, 35), TOWER_AIR, 0.5)


def grown(trees):
    return [(across_canal(name, wide, 0.36), x, foot) for name, wide, x, foot in trees]


def bank_sway():
    layer = blank(WIDTH)
    for picture, x, foot in grown(SLENDER):
        layer.alpha_composite(picture, (max(x, 0), foot - picture.height), (max(-x, 0), 0))

    return layer


def bank_with(lamps):
    layer = blank(WIDTH)
    stood(layer, grown(SLENDER), LINE, WATER, 34, 0.6)
    layer.paste((0, 0, 0, 0), (0, 0, WIDTH, LINE))
    rice = tones('5c7663', '748d6f', '93a57c')
    for x, across, seed in ((0, 96, 1), (196, 70, 2), (428, 88, 3), (520, 60, 4)):
        layer = paddy(layer, x, 158, across, 4, rice, seed)

    huts = [(across_canal('huts', 34, 0.3), 112, 158), (across_canal('rick', 17, 0.3), 82, 157),
            (across_canal('granary', 32, 0.24), 486, 146)]
    homes = [house(name, lamps) for name in HOUSES]
    shore = [(draw(), x, LINE) for draw, x in SHORES]
    reeds = [(across_canal('grass', across, 0.2), x, LINE + 1) for across, x in REEDS]
    stood(layer, grown(TREES) + huts + homes + shore + reeds, LINE, WATER, 34, 0.6)

    stage = [(boat_shed(), *SHED), (jetty(28, 11, BOARDS, 3), 410, 170), (jetty(36, 11, BOARDS, 5), 606, 170),
             (lantern('jetty' in lamps), JETTY_LAMP, 167)]
    stood(layer, stage, 170, WATER, 20, 0.6)
    stood(layer, [(dugout(30, BOARDS), 384, 171), (dugout(24, BOARDS), 456, 171),
                  (dugout(34, BOARDS), 648, 172), (dugout(26, BOARDS), 62, 170)],
          171, WATER, 10, 0.5)

    return glints(layer, [(0, 172, 720, 34), (300, 170, 400, 22)], SKYLIGHT, 29, 130)
