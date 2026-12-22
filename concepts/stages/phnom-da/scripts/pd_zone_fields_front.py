"""What stands in the water before the eye in the Drowned Fields, nearly silhouettes, every screen with
clumps of its own: rice, grass, reeds and cattails at sizes and turns that never come twice, a lotus,
the leaning stakes of an old fish fence."""
import numpy as np
from PIL import Image, ImageOps

from pd_art import graded, home
from pd_back_water_fields import FRONT_SHADE
from pd_back_water_kit import aired, few_colours
from pd_back_water_land import HEIGHT, blank
from pd_back_water_pieces import thing
from pd_dress_water_bamboo import BAMBOO
from pd_zone_fields_tools import bezier, bodied, line, massed, picture
from pd_zone_fields_tools import blank as clear

# front things: name, across (none for a picture of the game's own), column, how deep its foot is under
# the screen's last row, mirrored. The road's screens start at columns 0, 390, 640, 889, 1139 and 1388
FRONT = [
    ('reed', 52, -8, 10, False), ('grass', 38, 32, 8, True), ('grass', 26, 344, 2, False),
    ('lotus', None, 440, 0, False), ('rice', 38, 604, 14, False), ('reed', 36, 634, 20, True),
    ('clump-b', None, 742, 8, True), ('grass', 30, 872, 6, False), ('stakes', None, 906, 4, False),
    ('rice', 54, 1002, 22, True), ('clump-c', None, 1052, 12, False), ('grass', 36, 1192, 4, True), ('reed', 40, 1212, 12, False),
    ('lotus', None, 1272, 6, True), ('grass', 50, 1440, 14, True), ('clump-a', None, 1626, 6, True),
    ('rice', 40, 1726, 12, False), ('reed', 50, 1750, 8, True), ('stakes', None, 1830, 2, True),
    ('grass', 32, 1880, 5, False), ('clump-c', None, 1926, 4, True), ('reed', 44, 2060, 14, False), ('rice', 46, 2092, 16, True),
]
CANE = [BAMBOO[letter] for letter in 'hmmsdd']


def stakes():
    """Three stakes of a fish fence the flood has pushed over, each its own way, a rag of net on them."""
    out = clear(46, 44)
    line(out, (8, 14), (24, 20), BAMBOO['s'])
    line(out, (24, 20), (37, 13), BAMBOO['s'])
    for start, end in (((6, 44), (10, 6)), ((25, 44), (23, 15)), ((34, 44), (41, 3))):
        cane = bodied((46, 44), bezier(start, ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2), end), (4, 3), CANE,
                      lambda step, _: 1.5 * (step % 13 < 1.2))
        out = np.where(cane[..., 3:] > 0, cane, out)
    for x in range(26, 37):
        for y in range(20 - (x - 26) // 2, 31 - abs(x - 31)):
            if (x + y) % 4 == 0 or (x - y) % 4 == 0:
                out[y, x] = (*BAMBOO['s'], 255)

    return picture(out)


LEAF, STALK, BUD = ((84, 108, 62), (52, 72, 44)), (58, 70, 44), ((196, 150, 140), (150, 98, 100))


def leaf(out, middle, row, half):
    """One lotus leaf from its side: a wide soft hood, its rim let down in waves, lit along its top."""
    for column in range(-half, half + 1):
        share = column / half
        crown = row - round((1 - share ** 2) * half * 0.42)
        rim = row + 1 + round(np.sin(column * 0.9 + middle) * 0.8 + (abs(share) > 0.7))
        out[crown, middle + column] = (*LEAF[0], 255)
        out[crown + 1:rim + 1, middle + column] = (*LEAF[1], 255)
        if abs(share) < 0.6 and column % 4 == 1:
            out[crown + 1, middle + column] = (*LEAF[0], 255)

    return out


def lotus():
    """Lotus seen level with the water: three leaves on thin stalks and a bud standing over them."""
    out = clear(46, 42)
    leaves = ((12, 20, 16, 9), (32, 28, 29, 11), (17, 34, 20, 8))
    for x, y, foot, _ in leaves:
        for spot in bezier((foot, 42), (foot + 2, y + 10), (x, y), 60):
            out[min(41, int(spot[1])), int(round(spot[0]))] = (*STALK, 255)
    for spot in bezier((24, 42), (22, 24), (25, 10), 60):
        out[min(41, int(spot[1])), int(round(spot[0]))] = (*STALK, 255)
    for x, y, _, half in leaves:
        leaf(out, x, y, half)
    for row, (left, right) in enumerate(((25, 26), (24, 27), (23, 28), (23, 28), (23, 28), (24, 27))):
        out[4 + row, left:right] = (*BUD[1], 255)
        out[4 + row, left:left + 2] = (*BUD[0], 255)

    return picture(out)


DRAWN = {'stakes': stakes, 'lotus': lotus}


def front_thing(name, across):
    if across is not None:
        return thing(name, across)

    if name in DRAWN:
        return DRAWN[name]()

    return Image.open(home(f'fx/reed-{name}.png')).convert('RGBA')


# clumps from this column on stand before the road out to the canal, where one zone's air gives way to the
# next's: they stay in a still layer, the rest sway
STILL_FROM = 1870
BREADTH = {'reed': 2.4, 'rice': 2, 'grass': 1.8, 'lotus': 1.4, 'stakes': 0}


def swayed(piece, amount):
    """Leaning right with the wind: the higher the row the more, its foot still."""
    pixels = np.asarray(piece)
    height, width = pixels.shape[:2]
    out = np.zeros((height, width + 4, 4), np.uint8)
    for y in range(height):
        shift = round(amount * (1 - y / height) ** 1.4)
        out[y, 1 + shift:1 + shift + width] = pixels[y]

    return Image.fromarray(out)


def shown_part(name, across, under, mirrored):
    piece = aired(graded(front_thing(name, across), (0.62, 0.7, 0.62), 0.8), FRONT_SHADE, 0.4, 0.86, 3)
    piece = massed(piece, FRONT_SHADE) if name == 'rice' else piece
    piece = ImageOps.mirror(piece) if mirrored else piece

    return few_colours(piece.crop((0, 0, piece.width, piece.height - under)), 20)


def front():
    """The still ones, before the road out."""
    layer = blank(2220)
    for name, across, x, under, mirrored in FRONT:
        if x >= STILL_FROM:
            shown = shown_part(name, across, under, mirrored)
            layer.alpha_composite(shown, (x, HEIGHT - shown.height))

    return layer


def front_pieces():
    """Each swaying clump in three frames; prints where its middle is, for `CLUMPS` in the game's data."""
    out = {}
    for i, (name, across, x, under, mirrored) in enumerate(one for one in FRONT if one[2] < STILL_FROM):
        shown = shown_part(name, across, under, mirrored)
        for frame in range(3):
            out[f'fields-front-{i}-{frame}'] = swayed(shown, BREADTH.get(name, 2) * frame / 2)
        print(i, name, 'middle', x + 1 + shown.width // 2 - 390)

    return out
