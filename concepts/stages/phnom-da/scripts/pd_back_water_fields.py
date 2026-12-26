"""The Drowned Fields' back layers, from the far hill to the paddies behind the road."""
from pd_art import graded
from pd_back_water_far import belt, ridge, sugar_palm, tower
from pd_back_water_kit import aired, few_colours, ramped
from pd_back_water_land import bank, blank, dike, glints, paddy, stood
from pd_back_water_pieces import thing
from pd_back_water_tower import with_tower

AIR = (158, 174, 164)
WATER = (168, 180, 164)
SKYLIGHT = (208, 214, 190)


def tones(*colours):
    return [tuple(int(colour[i:i + 2], 16) for i in (0, 2, 4)) for colour in colours]


HILLS = tones('b2bcac', 'a5b2a5')
NEAR_HILLS = tones('94a59d', '8a9d96')
WOOD = tones('6f8583', '7a8f8b', '869a92', '95a79b')
PALM = tones('475b60', '556d6e', '69837f', '859c92')
GROVE = tones('52696a', '627973', '738b7c', '8a9f87')
DIKE = tones('6c8272', '849a7f', '9cae8a')
TOWER = {'stone': tones('54686a', '64797a', '788d83', '8fa08c'),
         'brick': tones('6f625d', '8c695f', 'a87d69'),
         'path': tones('75756b', '8b7d6c', '9b8d79')}

FAR_PALMS = [
    # crown, across, tall, lean, x, foot
    (3, 14, 38, 1, 22, 135), (0, 16, 48, 2, 34, 138), (6, 15, 40, -1, 50, 136),
    (1, 18, 57, -2, 58, 140), (4, 14, 36, 0, 74, 135),
    (5, 17, 52, 3, 128, 139),
    (2, 13, 34, 0, 206, 135), (7, 16, 46, -2, 218, 138), (3, 14, 40, 1, 233, 136),
    (1, 15, 41, 2, 300, 137), (6, 17, 52, -1, 312, 140),
    (4, 13, 33, 1, 478, 135), (0, 17, 50, -2, 490, 139), (6, 15, 42, 2, 504, 137),
    (1, 14, 37, 0, 524, 135), (5, 18, 54, 1, 548, 140),
]


def distant(name, across, share=0.45):
    """A far hamlet's thing in the palms' tones, a little of its own colour left."""
    if name in ('tree', 'bamboo'):
        return ramped(thing(name, across), GROVE)

    return few_colours(aired(thing(name, across), AIR, share), 8)


def fields_far():
    width = 584
    layer = blank(width)
    layer.alpha_composite(ridge(width, 103, 9, HILLS, 131, 3))
    layer.alpha_composite(ridge(width, 115, 6, NEAR_HILLS, 131, 8, 2))
    stood(layer, [(belt(width, 131, WOOD, seed=4), 0, 216)], 131, WATER, 9, 0.5)

    for x, y, across, seed in ((-6, 133, 150, 1), (170, 134, 120, 2), (396, 133, 190, 3),
                               (60, 137, 210, 4), (250, 141, 90, 5), (380, 143, 210, 6),
                               (-10, 146, 130, 7), (150, 150, 190, 8)):
        layer = dike(layer, x, y, across, DIKE, seed)
        layer = paddy(layer, x + 8, y - 1, across - 16, 2 + (y - 133) // 6, DIKE, seed + 20)

    # low behind its water and pale with the air: far off, but seen whole wherever a fight holds the road,
    # and lower than the stranded boat's keel and the sluice's beam, which pass before it
    hill = aired(tower(100, TOWER), AIR, 0.08, 0.34)
    hill = hill.crop((0, 0, hill.width, hill.height - 11))
    stood(layer, [(hill, 367, 139), (distant('tree', 17, 0.5), 365, 140),
                  (distant('bamboo', 13, 0.5), 381, 141), (distant('tree', 14, 0.5), 437, 140)], 140, WATER, 22, 0.55)

    palms = [(sugar_palm(which, across, tall, PALM, lean), x, foot)
             for which, across, tall, lean, x, foot in FAR_PALMS]
    hamlet = [(distant('huts', 24, 0.25), 80, 139), (distant('rick', 11, 0.25), 106, 139),
              (distant('granary', 17, 0.25), 114, 139), (distant('tree', 24), 246, 138),
              (distant('tree', 19), 530, 138)]
    for picture, x, foot in sorted(hamlet + palms, key=lambda one: one[2]):
        stood(layer, [(picture, x, foot)], foot, WATER, 16, 0.5)

    layer = glints(layer, [(0, 144, 572, 26), (20, 158, 552, 18)], SKYLIGHT, 5, 150)

    return with_tower(few_colours(layer, 48), 'small', (395, 77), AIR, 0.6)


MID_AIR = (146, 164, 154)


def hazy(name, across, share=0.2):
    return aired(thing(name, across), MID_AIR, share, share + 0.08)


SILTED = (150, 152, 130)


def close(name, across):
    """A near thing: rich and a little dark, so the road before it stays the sharpest."""
    return aired(graded(thing(name, across), (0.84, 0.88, 0.86), 0.86), MID_AIR, 0.05)


def close_bank(width, height, seed):
    return graded(bank(width, height, 392, 28, seed), (0.84, 0.88, 0.84), 0.86)


FRONT_SHADE = (16, 27, 26)
