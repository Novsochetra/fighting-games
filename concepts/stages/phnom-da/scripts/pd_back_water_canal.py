"""The Old Canal's far layer, the hill in the coming rain, and the rainy tones its far bank is painted
in (pd_zone_canal_bank.py)."""
from pd_art import graded
from pd_back_water_far import belt, ridge, sugar_palm
from pd_back_water_fields import tones
from pd_back_water_kit import aired, few_colours, ramped
from pd_back_water_land import bank, blank, dike, glints, paddy, stood
from pd_back_water_lit import openings
from pd_back_water_pieces import thing
from pd_back_water_tower import with_tower
from pd_zone_canal_hill import WOOD as HILL_WOOD
from pd_zone_canal_hill import wooded_hill

AIR = (134, 156, 162)
# far off the flood's silt is pale, the sky's pewter on it
WATER = (166, 160, 134)
SKYLIGHT = (196, 210, 212)

HILLS = tones('9db1b4', '90a5a9')
NEAR_HILLS = tones('84999e', '7a9095')
WOOD = tones('56707a', '627c84', '70898f', '7f979b')
PALM = tones('3a4f59', '4a616a', '5c757b', '768e90')
DIKE = tones('5d7672', '738a80', '8c9f8f')
TOWER = {'stone': tones('4a6068', '5b7278', '708789', '8da19c'),
         'brick': tones('67605f', '86706a', 'a78a7a'),
         'path': tones('6b7170', '7f7c74', '928b7e')}
BOARDS = tones('41474a', '5b605e', '77796f', '9ea192')

FAR_PALMS = [
    (3, 15, 46, 1, 30, 136), (0, 17, 56, 2, 44, 139), (6, 15, 44, -1, 62, 136),
    (5, 17, 58, 3, 132, 139), (2, 14, 42, 0, 146, 137),
    (7, 16, 50, -2, 236, 138), (3, 14, 40, 1, 250, 136),
    (4, 14, 42, 1, 446, 137), (0, 17, 56, -2, 462, 140), (6, 15, 46, 2, 478, 137),
]


def canal_far():
    width = 520
    layer = blank(width)
    layer.alpha_composite(ridge(width, 101, 10, HILLS, 131, 13))
    layer.alpha_composite(ridge(width, 113, 7, NEAR_HILLS, 131, 18, 2))
    stood(layer, [(belt(width, 131, WOOD, (18, 28), seed=14), 0, 216)], 131, WATER, 9, 0.5)
    for x, y, across, seed in ((-6, 134, 130, 1), (210, 135, 90, 2), (440, 134, 86, 3),
                               (70, 140, 170, 4), (260, 146, 130, 5)):
        layer = dike(layer, x, y, across, DIKE, seed + 40)
        layer = paddy(layer, x + 8, y - 1, across - 16, 2 + (y - 133) // 6, DIKE, seed + 60)

    hill = aired(wooded_hill(124, TOWER, 47), AIR, 0.0, 0.12)
    grove = [(ramped(thing(name, across), HILL_WOOD), x, foot)
             for name, across, x, foot in (('tree', 26, 306, 145), ('bamboo', 18, 330, 146),
                                           ('tree', 20, 412, 146), ('raintree', 30, 424, 145))]
    stood(layer, [(hill, 312, 145), *grove], 145, WATER, 24, 0.55)

    for which, across, tall, lean, x, foot in FAR_PALMS:
        stood(layer, [(sugar_palm(which, across, tall, PALM, lean), x, foot)], foot, WATER, 16, 0.5)

    layer = few_colours(glints(layer, [(0, 150, 510, 24)], SKYLIGHT, 25, 140), 48)

    return with_tower(layer, 'mid', (349, 48), AIR, 0.54)


RAIN = (0.8, 0.9, 0.94)


def across_canal(name, wide, share=0.26):
    return aired(graded(thing(name, wide), RAIN, 0.72), AIR, share, share + 0.06)


def openings_of(name, wide):
    house = thing(name, wide)
    foot = round(house.height * 0.76)

    return openings(house, (round(house.height * 0.4), foot), (3, 4))


def rainy_bank(width, height, seed):
    return aired(graded(bank(width, height, 240, 18, seed), RAIN, 0.7), AIR, 0.24)
