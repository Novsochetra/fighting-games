"""The Shrine Cave: haze with windows of day far off, a hall of columns and brimming terraces before it,
and near the road the folded curtains and the niche with its candles.
"""
import numpy as np
from PIL import Image

from pb_art import save
from pb_fit import folded, onto, palette_of, toward
from pb_layers_cave_kit import TALL, mirrored, placed
from pb_layers_cave_niche import burning
from pb_layers_cave_pale import shape, window
from pb_layers_cave_shrine_near import camp, front, near, niche_in_its_foot, openings, warming

HAZE_WIDE, HAZE_READ = 470, 540
HALL_WIDE, HALL_READ, LOW = 720, 430, -26
MIST = (0xc2, 0xe2, 0xd0)
COOL = (0xb0, 0xd8, 0xc8)
FLOOR = [(0x9c, 0xcc, 0xb8), (0x8c, 0xc0, 0xae), (0x7e, 0xb4, 0xa4)]


def far_floor(rng):
    # what the windows stand on: three pale folds of the cave's own floor, one before the other
    values = np.zeros((TALL, HAZE_WIDE, 4), np.uint8)
    for tone, base, lift in zip(FLOOR, (103, 119, 143), (9, 6, 5)):
        x = 0
        while x < HAZE_WIDE:
            run = int(rng.integers(2, 13))
            peak = lift if rng.random() < 0.22 and run < 7 else 0
            top = base - peak + int(rng.integers(-2, 3)) + round(5 * np.sin(x / 41 + base))
            values[top:, x:x + run] = (*tone, 255)
            x += run

    return Image.fromarray(values, 'RGBA')


def haze():
    items = [
        (Image.new('RGBA', (HAZE_WIDE, TALL), (*FLOOR[0], 255)), 0, 0),
        (window('twins', HAZE_READ), 96, -30),
        (mirrored(window('twins', HAZE_READ)), 326, -32),
        (window('bright', HAZE_READ), 164, -26),
        (window('bright', HAZE_READ).crop((0, 0, 92, 303)), 386, -30),
        (window('dawn', HAZE_READ), -2, -28),
        (far_floor(np.random.default_rng(4)), 0, 0),
    ]

    return toward(placed(HAZE_WIDE, items), MIST, 0.22)


def hall():
    """The painting's own land with its columns where they stand, and past its great stairs the same
    land turned about and set lower, so the hall runs on without the eye finding it twice."""
    land = shape('land', HALL_READ)
    items = [
        (shape('tall', HALL_READ), 109, LOW),
        (shape('bell', HALL_READ), 200, LOW),
        (mirrored(shape('bell', HALL_READ)), 628, LOW + 36),
        (shape('spire', HALL_READ), 596, LOW + 44),
        (mirrored(land), 362, LOW + 12),
        (shape('spire', HALL_READ), 252, LOW),
        (land, 0, LOW),
    ]

    return warming(toward(placed(HALL_WIDE, items), COOL, 0.5), (560, 700))


def offered(picture):
    # the offerings are few pixels among much stone: their colours get places of their own
    kept = np.array([(0x74, 0x80, 0x3c), (0x96, 0xa0, 0x4c), (0xf2, 0xa2, 0x34), (0xda, 0x74, 0x2c), (0xb0, 0x5c, 0x34), (0x74, 0x3c, 0x2c)], float)

    return onto(picture, np.concatenate([palette_of([picture], 26), kept]))


def build():
    save(folded(haze(), 32), 'shrine-haze.png')
    save(folded(hall(), 32), 'shrine-hall.png')
    save(folded(near(), 32), 'shrine-near.png')
    save(folded(camp(), 32), 'shrine-camp.png')
    save(folded(openings(), 16), 'shrine-day.png')
    save(offered(niche_in_its_foot()), 'shrine-niche.png')
    save(burning(), 'shrine-niche-flow.png')
    save(folded(front(), 16), 'shrine-front.png')
