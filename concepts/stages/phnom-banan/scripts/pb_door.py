"""Phnom Banan's end door, the gate tower at the right end of the summit (`pb-door-end-b`): put on the
game's pixels at two a world pixel, its doorway made tall enough to walk into by repeating a run of
the jambs, courses taken out of the tower and the plinth so it stands under the screen's top, lit for
the evening and dressed, and written with its turned-round twin to assets/sprites/props/doors/.
Prints the numbers src/data/doors.js needs.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 pb_door.py
"""
import sys

import numpy as np
from PIL import Image, ImageOps

from pb_art import GAME, MISSION, painting, trimmed
from pb_door_light import cooled, evening, rimmed
from pb_door_trim import dressed
from pb_quilt import shorter

ROOT = MISSION.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
import side_doors  # noqa: E402

DOORS = GAME / 'sprites/props/doors'
# the source's width in game pixels: its own size at two sprite pixels a world pixel
SOURCE_WIDTH = 360
# a run of the jambs repeated, so that the doorway is DOOR_TALL
JAMB_RUN = (192, 210)
# courses taken out, top first: [rows, within these rows of the source once the jambs are longer]
COURSES = [(27, (72, 108)), (6, (158, 178)), (22, (260, 303))]
# how much of the building is kept: what stands past the road's end is never seen
WIDTH = 250
COOL_STEPS = [(148, 0.14), (176, 0.2)]


def lengthened(picture):
    values = np.asarray(picture)
    top, bottom = JAMB_RUN
    rows = [*range(bottom), *range(top, values.shape[0])]

    return Image.fromarray(values[rows])


def cut():
    whole = trimmed(painting('door-end-b', width=SOURCE_WIDTH, colours=40))
    tall = lengthened(whole)
    for rows, between in COURSES:
        tall = shorter(tall, rows, between)

    tall = trimmed(tall)

    return tall.crop((0, 0, WIDTH, tall.height))


def door():
    whole = cut()
    opening = side_doors.doorway(whole.convert('RGB'), (105, whole.height - 62))
    lit = rimmed(cooled(evening(whole), COOL_STEPS))
    sprite = dressed(lit, opening)

    return sprite, {'width': sprite.width, 'feetY': sprite.height - 1, 'opening': opening,
                    'steps': side_doors.steps(sprite, opening[3])}


if __name__ == '__main__':
    sprite, numbers = door()
    side_doors.save(sprite, DOORS / 'phnom-banan.png')
    side_doors.save(ImageOps.mirror(sprite), DOORS / 'phnom-banan-out.png')
    print('phnomBananDoor', numbers, sprite.size)
