"""The Stilt Village's back layers: the hill now near in the rain, the village's far side, its three
big houses with their lamps lit, and what is moored and stacked under the decks."""
import numpy as np
from PIL import Image

from pd_art import graded
from pd_back_water_far import belt, ridge, sugar_palm
from pd_back_water_fields import FRONT_SHADE, tones
from pd_back_water_kit import aired, few_colours, picture_of, pixels_of, ramped
from pd_back_water_land import HEIGHT, bank, blank, glints, stood
from pd_back_water_lit import dugout, jetty, lit, openings, smoke
from pd_back_water_pieces import thing
from pd_back_water_tower import with_tower
from pd_back_water_village_front import OWN, in_front_tones, roped
from pd_back_water_village_hill import near_hill
from pd_back_water_village_lived import flowering, half_shut, lived_roof, soft_panes, young_palm
from pd_back_water_village_storm import stormed

AIR = (118, 142, 150)
STORM_AIR = (98, 118, 128)
WATER = (134, 154, 158)
SKYLIGHT = (178, 196, 200)

HILLS = tones('88a0a6', '7b949b')
NEAR_HILLS = tones('6f8890', '667f88')
WOOD = tones('466069', '516c74', '5f7a81', '6f898e')
PALM = tones('2f454f', '3f5761', '506a72', '678186')
TOWER = {'stone': tones('3c535c', '4c666e', '617c81', '80979a'),
         'brick': tones('5f5658', '85675e', 'ad8573'),
         'path': tones('66605f', '806b62', '9b8070'),
         'worn': tones('5f6b6e', '737a78', '8a8a82')}
BOARDS = tones('2c2f32', '4a4a47', '6a675d', '95927f')
RAIN = (0.78, 0.88, 0.92)

FAR_PALMS = [
    (5, 18, 62, 3, 18, 140), (0, 17, 54, -1, 38, 138), (6, 16, 48, 2, 58, 137),
    (3, 16, 50, -2, 150, 138), (7, 18, 62, 2, 166, 141), (2, 15, 46, 0, 188, 137),
    (4, 16, 52, 1, 470, 139), (0, 18, 60, -2, 488, 141),
]


def village_far():
    width = 520
    layer = blank(width)
    layer.alpha_composite(ridge(width, 97, 11, HILLS, 131, 23))
    layer.alpha_composite(ridge(width, 110, 8, NEAR_HILLS, 131, 28, 3))
    stood(layer, [(belt(width, 131, WOOD, (22, 34), seed=24), 0, 216)], 131, WATER, 10, 0.5)

    hill = near_hill(270, 150, TOWER, AIR)
    grove = [(ramped(thing(name, across), WOOD), x, foot)
             for name, across, x, foot in (('tree', 34, 262, 149), ('bamboo', 24, 292, 150),
                                           ('raintree', 40, 396, 149), ('tree', 26, 430, 150))]
    stood(layer, [(hill, 353 - hill.width // 2, 149), *grove], 149, WATER, 28, 0.55)
    for which, across, tall, lean, x, foot in FAR_PALMS:
        stood(layer, [(sugar_palm(which, across, tall, PALM, lean), x, foot)], foot, WATER, 16, 0.5)

    layer = stormed(few_colours(glints(layer, [(0, 152, 510, 24)], SKYLIGHT, 35, 130), 48), 0.75)

    return with_tower(layer, 'large', (323, 9), STORM_AIR, 0.5)


def rained(name, across, share=0.2):
    return aired(graded(thing(name, across), RAIN, 0.78), AIR, share, share + 0.08)


# windows and doors to light in the far houses, as shares of the house: left, top, right, bottom
LAMPS = {
    'hut': [(0.19, 0.44, 0.28, 0.53), (0.72, 0.44, 0.81, 0.53)],
    'tiled': [(0.15, 0.51, 0.3, 0.78)],
}


def lamplit(name, across, share):
    plain = thing(name, across)
    boxes = [tuple(round(edge * side) for edge, side in zip(box, plain.size * 2))
             for box in LAMPS[name]]

    return lit(rained(name, across, share), boxes, 5)


def rainy_bank(width, height, seed, share=0.2):
    return aired(graded(bank(width, height, 280, 22, seed), RAIN, 0.75), AIR, share)


def village_mid():
    """0.25. Low roofs in the middle, so the tower stands clear over them, and nothing tall behind the
    gap between the market and the long house, where a jump is judged."""
    layer = blank(800)
    stood(layer, [(rained('granary', 30, 0.34), 476, 151), (rained('huts', 38, 0.34), 520, 152),
                  (rained('banana-c', 34, 0.36), 566, 152),
                  (jetty(150, 12, BOARDS, 7), 464, 157)], 157, WATER, 26)
    stood(layer, [(rained('coconuts', 58, 0.26), 6, 154), (rained('tree', 88, 0.24), 146, 156),
                  (lamplit('hut', 66, 0.2), 72, 158),
                  (rained('bamboo', 50, 0.26), 236, 156),
                  # no lamp in it: its window would show as an orange scrap in the gap and under the market
                  (rained('tiled', 48, 0.3), 280, 159),
                  (rainy_bank(150, 6, 41), -20, 162), (rainy_bank(212, 7, 42), 128, 163),
                  (rainy_bank(96, 6, 43), 330, 162)], 163, WATER, 44)
    stood(layer, [(rained('raintree', 104, 0.22), 690, 156), (rained('coconuts', 54, 0.26), 612, 155),
                  (lamplit('hut', 62, 0.2), 648, 158),
                  (rainy_bank(120, 6, 44), 596, 162), (rainy_bank(110, 7, 45), 700, 163)],
          163, WATER, 44)
    layer = glints(layer, [(0, 172, 790, 46)], SKYLIGHT, 37, 120)

    return stormed(few_colours(layer, 64), 0.9)


HOUSES = [
    # name, across, its lit openings, where its floor is, column, the row its posts stand at, and
    # how far into the rain it stands. The thatched one stands a step back behind the market, so the
    # stall wins; no house stands behind the drowned yard, so its lift net hangs against the rain
    ('thatch', 173, (2,), 0.68, 250, 176, 0.18),
    # its lit half door stands clear over the bridge head's deck, and the crane's jar against open rain
    ('gable', 105, (0, 1), 0.84, 936, 161, 0.2),
]
DIM = np.array([(34, 38, 38), (46, 46, 42), (60, 52, 44), (96, 58, 38), (132, 72, 40)])


def dim(picture, boxes):
    """The openings with no lamp: a back wall in the dusk of the room, a hearth's last embers low
    in it, never a black hole."""
    pixels = pixels_of(picture)
    for left, top, right, bottom in boxes:
        inside = pixels[top:bottom, left:right]
        y, x = np.mgrid[0:bottom - top, 0:right - left]
        middle = (right - left - 1) / 2
        ember = np.hypot((x - middle) * 1.4, (bottom - top - 1 - y) * 1.2)
        level = np.clip(np.where(ember < 2.2, 4, np.where(ember < 4, 3, 1 + (y > (bottom - top) / 2))), 0, 4)
        level = np.where((x % 3 == 2) & (level < 3), level - 1, level)
        dark = inside[..., :3].max(-1) < 40
        inside[dark, :3] = DIM[level][dark]

    return picture_of(pixels)


def house(name, across, which, floor, air):
    plain = thing(name, across)
    rows = (round(plain.height * 0.42), round(plain.height * floor))
    found = openings(plain, rows, (5, 8))
    farther = max(0.0, air - 0.06)
    aired_house = aired(graded(plain, (0.8, 0.88, 0.92), 0.86 - farther, 50 * farther), AIR, air)
    unlit = [box for i, box in enumerate(found) if i not in which]

    glowing = [found[i] for i in which]
    whole = soft_panes(lit(dim(aired_house, unlit), glowing, 9), glowing)

    return lived_roof(whole) if name == 'thatch' else half_shut(whole, glowing[0])


# a banana is seen three times in the zone and never twice the same: one plain, one turned round and
# in flower; a papaya and a young sugar palm stand where two more would
FRONDS = [('coconuts', 66, 176, 172), ('banana-b', 64, 128, 172), ('papaya', 52, 428, 172),
          ('young-palm', 36, 588, 173), ('tree', 62, 752, 172), ('flowering', 60, 846, 172),
          ('coconuts', 62, 1010, 172), ('banana-a', 62, 1064, 172)]
GROWN = {'flowering': flowering, 'young-palm': young_palm}


def village_fronds():
    """0.45, just behind the houses: every crown and banana among them, on a picture of their own that
    the storm can bend."""
    layer = blank(1132)
    stood(layer, [(near_rain(name, across, HAZED.get(name, 0.08)), x, foot) for name, across, x, foot in FRONDS],
          176, WATER, 38)

    return stormed(few_colours(layer, 40), 0.6)


def village_houses():
    """0.45. Each house takes a screen of its own; between them open rain over open water."""
    layer = blank(1132)
    stood(layer, [(rainy_bank(150, 6, 51, 0.1), 110, 176), (rainy_bank(70, 6, 52, 0.1), 420, 176),
                  (rainy_bank(96, 6, 53, 0.1), 540, 176), (rainy_bank(180, 7, 54, 0.1), 740, 176),
                  (rainy_bank(130, 6, 55, 0.1), 1002, 176)], 176, WATER, 38)
    for name, across, which, floor, x, foot, air in HOUSES:
        stood(layer, [(house(name, across, which, floor, air), x, foot)], foot, WATER, 40, 0.62)

    stood(layer, [(dugout(44, BOARDS), 372, 184), (dugout(42, BOARDS), 792, 184),
                  (jetty(56, 14, BOARDS, 11), 734, 184), (dugout(40, BOARDS), 1012, 183)],
          184, WATER, 16)

    return stormed(few_colours(layer, 64), 0.7)


# the round tree is seen through the decks' bays: never darker than their posts, and its foot
# fading into the rain over the water
HAZED = {'tree': 0.3}


def near_rain(name, across, share=0.08):
    picture = GROWN[name](across) if name in GROWN else thing(name, across)

    return aired(graded(picture, (0.74, 0.84, 0.88), 0.8), AIR, share, share * 1.9 if share > 0.1 else None)


def village_smoke():
    """0.45, the houses' own pace: thin smoke from the kitchens, over the ridges."""
    layer = blank(1132)
    pale, dim = (184, 194, 194), (112, 130, 138)
    for x, foot, seed, colour in ((372, 56, 1, dim), (640, 44, 2, dim), (966, 96, 3, pale)):
        plume = smoke(34, foot, colour, seed, 16)
        layer.alpha_composite(plume, (x, 0))

    return layer


def village_near():
    """0.6. Low in the picture, under the decks: jars on low stages, moored boats and
    reeds, still in sight as the water climbs, then gone one by one."""
    layer = blank(1376)
    # no fish rack here: the porch of the long house has the village's own right before it
    for name, across, x in (('jars', 51, 344), ('jars', 51, 1246)):
        stage = jetty(across + 22, 14, BOARDS, x, 3)
        stood(layer, [(near_rain(name, across, 0.02), x, 186), (stage, x - 11, 199)], 199, WATER, 16)

    for x, across in ((120, 50), (240, 54), (560, 56), (930, 50), (1120, 54)):
        second = [(dugout(across - 12, BOARDS), x + 24, 202)] if x % 3 == 0 else []
        stood(layer, [(dugout(across, BOARDS), x, 199), *second], 200, WATER, 12)

    for x, across in ((50, 40), (452, 36), (660, 42), (1010, 38), (1330, 42)):
        stood(layer, [(low_green('reed', across), x, 206), (low_green('grass', across), x + 20, 206)],
              204, WATER, 10)

    return few_colours(layer, 48)


def low_green(name, across):
    return aired(graded(thing(name, across), (0.5, 0.62, 0.64), 0.6), AIR, 0.12)


# set where the road leaves room: over piers and open water, clear of the duck house, the boats and
# the lamps' light, each as it stands in the middle of the screen; every other clump turned round
# and each a size of its own, so no screen has the same mark twice
FRONT = [
    # name, across, column, how deep its foot is under the screen's last row, turned round
    ('reed', 44, 477, 10, False), ('grass', 38, 509, 4, True), ('lotus', 44, 655, 12, False),
    ('reed', 36, 776, 12, True), ('bamboo', 24, 925, 0, False), ('grass', 52, 994, 6, False),
    ('basket', 40, 1222, 0, False), ('reed', 48, 1330, 12, False), ('stake', 30, 1436, 10, False),
    ('reed', 38, 1605, 10, True), ('grass', 34, 1637, 4, True), ('prow', 80, 1784, 6, False),
    ('grass', 50, 1922, 6, True), ('lotus', 44, 2031, 12, True),
    ('reed', 46, 2125, 12, True), ('grass', 36, 2236, 8, False),
]


def front_thing(name, across):
    if name in OWN:
        return OWN[name]()

    return roped(thing(name, across)) if name == 'post' else thing(name, across)


def village_front():
    layer = blank(2528)
    for name, across, x, under, turned in FRONT:
        green = name in ('reed', 'grass', 'lotus')
        tone = (0.56, 0.68, 0.64) if green else (0.52, 0.56, 0.56)
        piece = aired(graded(front_thing(name, across), tone, 0.7), FRONT_SHADE, 0.36, 0.84, 3)
        piece = piece.transpose(Image.FLIP_LEFT_RIGHT) if turned else piece
        shown = piece.crop((0, 0, piece.width, piece.height - under))
        layer.alpha_composite(shown, (x, HEIGHT - shown.height))

    return in_front_tones(layer)
