"""Banteay Srei's end door, the last door of the game: the small sanctuary hall on the court's plinth
(`bs-door-end`), cut as every road's door is (`tools/side_doors.py`): keyed on its own drifting
magenta, its doorway DOOR_HEIGHT sprite pixels tall, its dark doorway warm brown with one tiny gold
lamp far inside, folded, and written with its turned-round twin to assets/sprites/props/doors/.
Prints the numbers src/data/doors.js needs.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bs_door.py
"""
import sys

import numpy as np
from PIL import ImageOps

from bs_art import AIR, array, keyed, picture, rimmed
from bs_cut import ROOT, filled_holes

sys.path.insert(0, str(ROOT / 'tools'))
import side_doors  # noqa: E402

PICK = 'bs-door-end'
# the doorway in the painting (its dark is shaded unevenly, so its box is given)
DOORWAY = (318, 508, 388, 742)
LAMP = (255, 214, 120)


def lamp_inside(image, box):
    # one tiny gold flame far inside, low in the doorway's dark, and its faint warmth round it
    values = array(image)
    x, y = (box[0] + box[2]) // 2 + 2, box[3] - (box[3] - box[1]) // 3
    values[y - 2:y + 1, x, :3] = LAMP
    values[y, x - 1:x + 2, :3] = (230, 150, 70)
    values[y - 4:y + 4, x - 3:x + 4, :3] += (np.array((120, 60, 20)) - values[y - 4:y + 4, x - 3:x + 4, :3]) * 0.25

    return picture(values)


def door():
    painted = side_doors.without_band(filled_holes(keyed(PICK)))
    _, painted_top, _, painted_bottom = painted.getchannel('A').getbbox()
    box = DOORWAY
    scale = min(side_doors.DOOR_HEIGHT / (box[3] - box[1]), side_doors.MOST_HEIGHT / (painted_bottom - painted_top))
    building = side_doors.main_part(side_doors.resized(painted, scale))

    left, top, right, bottom = building.getchannel('A').getbbox()
    sprite = side_doors.fold(building.crop((left, top, right, bottom)), side_doors.COLOURS)
    shift = left + sprite.width % 2
    sprite = side_doors.even(sprite)
    opening = [round(box[0] * scale) - shift, round(box[1] * scale) - top,
               round(box[2] * scale) - shift, round(box[3] * scale) - top]
    sprite = lamp_inside(sprite, opening)

    return sprite, {'width': sprite.width, 'feetY': sprite.height - 1, 'opening': opening,
                    'steps': side_doors.steps(sprite, opening[3])}


if __name__ == '__main__':
    sprite, numbers = door()
    sun = AIR['court']['sun']
    # the sun is on the right in the court, whichever way the door is turned
    side_doors.save(rimmed(sprite, sun, 2, 0.35), side_doors.OUT / 'banteay-srei.png')
    side_doors.save(rimmed(ImageOps.mirror(sprite), sun, 2, 0.35), side_doors.OUT / 'banteay-srei-out.png')
    print('banteay-srei', numbers)
