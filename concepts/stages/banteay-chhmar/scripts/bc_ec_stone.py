"""Stone drawn by code for the dressing: single blocks with lichen on them, the ragged edges of a
broken wall and the lotus bud of a carved crest. One ramp per zone, lit from the upper left.
"""
import numpy as np
from PIL import Image

from bc_art import trimmed
from bc_ec_lib import Brush

LICHEN = {'gallery': ('leaf', 3), 'yard': ('moss', 4), 'heart': ('moss', 3)}


def lichen(brush, ramp, width, height, how_many):
    """Small rust or sage crusts, only on stone already there."""
    other, tone = LICHEN.get(ramp, ('moss', 3))
    paint = Brush(width, height, other, seed=brush.dice.randint(1, 999))
    solid = brush.image.getchannel('A').load()
    for _ in range(how_many):
        x, y = brush.dice.randrange(width), brush.dice.randrange(height)
        for step in range(brush.dice.randint(2, 6)):
            px, py = x + step % 3, y + step // 3
            if px < width and py < height and solid[px, py]:
                paint.dot(px, py, tone - (step % 2))

    brush.image.alpha_composite(paint.image)


def block(width, height, ramp, seed, base=3):
    brush = Brush(width, height, ramp, seed)
    brush.stone(0, 0, width - 1, height - 1, base)
    lichen(brush, ramp, width, height, width * height // 90)

    return brush.image


def ragged_top(picture, seed, depth=9):
    """Bites a picture's top ragged and darkens the broken edge."""
    brush = Brush(picture.width, picture.height, 'gallery', seed)
    image = picture.copy()
    pixels = image.load()
    bite = brush.dice.randint(2, depth)
    for x in range(picture.width):
        bite = max(1, min(depth, bite + brush.dice.choice((-2, -1, 0, 0, 1, 2))))
        for y in range(bite):
            pixels[x, y] = (0, 0, 0, 0)

        if pixels[x, bite][3]:
            pixels[x, bite] = (*brush.ramp[0], 255)

    return image.crop(image.getbbox())


def lotus_bud(ramp='gallery'):
    brush = Brush(9, 13, ramp, 5)
    brush.poly([(4, 0), (7, 4), (8, 8), (6, 11), (2, 11), (0, 8), (1, 4)], 0)
    brush.poly([(4, 2), (6, 5), (6, 9), (2, 9), (2, 5)], 3)
    brush.line([(3, 4), (3, 8)], 4)
    brush.line([(4, 3), (4, 9)], 1)
    brush.rect(1, 11, 7, 12, 0)
    brush.rect(2, 11, 6, 11, 4)

    return brush.image


def ragged_sides(picture, seed, sides):
    """Breaks each cut side named into steps of broken stone, narrowing as it rises, so that no
    edge of a cut runs straight."""
    values = np.asarray(picture).copy()
    height, width = values.shape[:2]
    dice = np.random.default_rng(seed)
    for side in sides:
        view = values[:, ::-1] if side == 'right' else values
        inset = 3
        for y in range(height - 1, -1, -1):
            if (height - y) % 7 == 0:
                inset = int(np.clip(inset + dice.integers(-1, 6), 0, width // 4))

            view[y, :inset] = 0
            if view[y, inset, 3]:
                view[y, inset] = (10, 20, 28, 255)

    return trimmed(Image.fromarray(values, 'RGBA'))
