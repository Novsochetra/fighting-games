"""The Carved Gallery's own two picture decks: the last standing bays of its corbel vault, calm and in
the wall's own grey, and the raiders' stage with its rope rail, from the ordered pictures.
"""
import numpy as np
from PIL import Image

from bc_art import graded
from bc_ec_lib import RAMPS, Brush, blank, cols_of, given, put, reramp, small

# what grows on the wall's picture
RAMPS['olive'] = [(24, 40, 44), (40, 64, 60), (72, 92, 66), (92, 108, 72), (118, 130, 82), (152, 158, 98)]

WIDE = 112
# the rows of the ordered vault that are kept: buds and coping, frieze, moulding, capitals, a stretch
# of shaft, bases; what is left out is its red joint course and most of the shafts
KEPT = ((0, 18), (21, 35), (41, 45), (50, 74), (74, 84), (112, 134))
BUDS = 8
FRIEZE = (13, 21)
PILLARS = (5, 50, 95)


def leaf_band(brush, x0, x1, y):
    """The frieze: pointed leaves a tone over their ground, no black between them."""
    brush.rect(x0, y, x1, y + 7, 1)
    brush.rect(x0, y + 1, x1, y + 6, 2)
    for x in range(x0 + 2, x1 - 6, 8):
        for row, (left, right) in enumerate(((3, 3), (2, 4), (1, 5), (1, 5), (2, 4), (3, 3))):
            brush.rect(x + left, y + 1 + row, x + right, y + 1 + row, 3)

        brush.dot(x + 2, y + 2, 4)
        brush.dot(x + 1, y + 3, 4)
        brush.rect(x + 3, y + 3, x + 3, y + 5, 2)


def shaft(brush, x0, x1, y0, y1):
    """A pillar's face without its scrollwork, which at this size is only noise."""
    brush.rect(x0, y0, x1, y1, 3)
    brush.rect(x0, y0, x0, y1, 4)
    middle = (x0 + x1) // 2
    for step, half in enumerate((0, 1, 2, 1, 0)):
        brush.rect(middle - half, y0 + 1 + step, middle + half, y0 + 1 + step, 2)


def age(picture, seed):
    """Rust lichen on what faces the sun, moss along the ledges, one creeper over the edge."""
    width, height = picture.size
    solid = picture.getchannel('A').load()
    rust, moss = Brush(width, height, 'leaf', seed), Brush(width, height, 'olive', seed + 1)
    for _ in range(12):
        x, y = rust.dice.randrange(2, width - 14), rust.dice.choice((BUDS + 1, BUDS + 2, BUDS + 13, 33))
        rust.rect(x, y, x + rust.dice.randint(1, 3), y, 2)
        rust.dot(x + 1, y + 1, 3)

    for _ in range(9):
        x = moss.dice.randrange(1, width - 12)
        moss.rect(x, BUDS, x + moss.dice.randint(3, 8), BUDS, 4)
        moss.rect(x + 1, BUDS + 1, x + 4, BUDS + 1, 3)

    for x, long in ((8, 9), (11, 17), (14, 12), (80, 14), (83, 8)):
        for y in range(BUDS, BUDS + 5 + long):
            sway = (y // 4) % 2
            moss.dot(x + sway, y, 3 if y % 3 else 4)
            if y % 4 == 1:
                moss.rect(x + sway - 1, y, x + sway + 1, y, 4)

    for layer in (rust.image, moss.image):
        spots = layer.load()
        for y in range(BUDS + 30):
            for x in range(width):
                if spots[x, y][3] and not solid[x, y] and layer is rust.image:
                    spots[x, y] = (0, 0, 0, 0)

        picture.alpha_composite(layer)

    return picture


def vault():
    """112 wide, three pillars; row 8 is walked, the ridge's buds stand over it."""
    whole = graded(given('gallery-vault'), saturation=0.15).crop((8, 0, 168, 134))
    values = np.asarray(whole)
    kept = Image.fromarray(np.concatenate([values[top:foot] for top, foot in KEPT]))
    picture = reramp(small(kept, WIDE / kept.width, 24), 'gallery')
    brush = Brush(*picture.size, 'gallery', 31)
    leaf_band(brush, 3, WIDE - 4, FRIEZE[0])
    for x in PILLARS:
        shaft(brush, x, x + 10, 42, 50)

    picture.alpha_composite(brush.image)
    values = np.asarray(picture).copy()
    # half a bud and the frieze's last leaf would end on the picture's upright edge
    values[:BUDS, WIDE - 7:] = 0
    values[FRIEZE[0]:FRIEZE[1], WIDE - 2:] = 0

    return age(Image.fromarray(values), 5)


def rail_stage():
    """The ordered stage at 128 across: a stretch of its plain planks is left out on either side of
    its middle post. Row 27 is walked."""
    whole = given('raider-stages', 440)
    stage = whole.crop((271, 62, 429, 139))
    left, right = stage.crop((0, 0, 79, 77)), stage.crop((79, 0, 158, 77))
    canvas = blank(128, 75)
    halves = (cols_of(left, 64, (38, 60)), cols_of(right, 64, (22, 38)))
    for x, half in zip((0, 64), halves):
        put(canvas, half.crop((0, 0, 64, 75)), x, 0)

    return railed(graded(small(canvas, 1, 15), (0.86, 0.84, 0.88), 0.66))


def railed(stage):
    """Its rope again in one sag, as the parts left out would break it."""
    values = np.asarray(stage).copy()
    values[4:21, 16:110] = 0
    brush = Brush(*stage.size, 'rope', 3)
    sag = [(x, 6 + round(11 * (1 - ((x - 62.5) / 48) ** 2))) for x in range(15, 111)]
    for x, y in sag:
        brush.rect(x, y, x, y + 1, 4 if x % 3 else 2)
        brush.dot(x, y + 2, 0)

    out = Image.fromarray(values)
    out.alpha_composite(brush.image)

    return out


def deck_pieces():
    return {
        'bcGalleryVault112': {'frames': [vault()], 'walk': BUDS},
        'bcGalleryStage128': {'frames': [rail_stage()], 'walk': 27},
    }
