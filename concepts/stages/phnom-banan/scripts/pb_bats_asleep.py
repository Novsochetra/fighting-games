"""The Deep's sleeping bats, cut out of one painting (chatgpt/bats-asleep): now and then a few of a crowd stretch
in their sleep. They are stretched in the painting, and the user's Pixelize makes every picture's pixels, in one
set of colours.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_bats_asleep.py
"""
import numpy as np
from PIL import Image

from pb_art import MISSION, cleared, save
from pb_one_sheet import pixelized
from pb_painted_parts import boxes, quieter

COLOURS = 16
GREY, LIGHT = 0.3, 0.88
# as they lie in the painting: how wide in the game, and who stretches in each picture after the first, as shares of
# the crowd's width
CROWDS = {
    'great': (106, ((0.14, 0.78), (0.42, 0.93), (0.27, 0.58))),
    'dozen': (66, ((0.14, 0.7), (0.46, 0.93), (0.3, 0.8))),
    'row': (46, ((0.45,), (0.8, 0.23), (0.07, 0.66))),
}
# in game pixels: how far one stretches, and how wide he is
STRETCH, BAT = 1.4, 9
STONE = 0.2


def stretched(picture, scale, spots):
    """each of `spots` is drawn out downward, all of it from where his feet hold on"""
    values = np.asarray(picture)
    tall, wide = values.shape[:2]
    rows, columns = np.mgrid[0:tall, 0:wide].astype(float)
    pull = np.zeros(wide)
    for spot in spots:
        away = np.abs(np.arange(wide) - spot * wide) / (BAT * scale)
        pull = np.maximum(pull, np.clip(1.5 - away, 0, 1))

    down = np.clip((rows / tall - STONE) / (1 - STONE), 0, 1) * pull * STRETCH * scale
    source = np.clip(np.round(rows - down), 0, tall - 1).astype(int)

    return Image.fromarray(values[source, columns.astype(int)])


def parts():
    # the Deep is dark and blue: they sleep in its shade
    painted = quieter(cleared(Image.open(MISSION / 'chatgpt/bats-asleep.png')), GREY, LIGHT)
    found = boxes(painted)
    high = sorted(box for box in found if box[3] < painted.height / 2)
    low = sorted(box for box in found if box[3] >= painted.height / 2)
    named = []
    for (name, (wide, turns)), (left, top, right, bottom) in zip(CROWDS.items(), (*high, low[0])):
        scale = (right - left) / wide
        crowd = painted.crop((left, top, right, bottom + round(2 * scale)))
        size = wide, round(crowd.height / scale)
        named += [(f'{name}-{number}', (stretched(crowd, scale, spots), size)) for number, spots in enumerate(((), *turns))]

    return named


def build():
    named = parts()
    for (name, _), picture in zip(named, pixelized('bats-asleep', [part for _, part in named], COLOURS)):
        save(picture, f'dress/dp-sleepers-{name}.png')
        print(name, picture.size)


if __name__ == '__main__':
    build()
