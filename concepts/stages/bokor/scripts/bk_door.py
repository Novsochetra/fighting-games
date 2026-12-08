"""Bokor's end door, the beacon house on the hotel's roof (`bk-door-end`), cut as every road's door is
(`tools/side_doors.py`): keyed, its doorway DOOR_HEIGHT sprite pixels tall, folded, and written
with its turned-round twin to assets/sprites/props/doors/. Prints the numbers door-sprites.js
needs.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_door.py
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / 'tools'))
import side_doors  # noqa: E402
from bk_moon import moon_rimmed  # noqa: E402

PICK = 'bk-door-end'
# the doorway in the painting: Krea shaded its dark unevenly, so its box is given
DOORWAY = (378, 495, 438, 714)


def door():
    painting = Image.open(Path.home() / f'ComfyUI-Shared/output/bokor/{PICK}_00001_.png').convert('RGB')
    keyed = side_doors.without_band(side_doors.unmixed(painting))
    _, painted_top, _, painted_bottom = keyed.getchannel('A').getbbox()
    box = DOORWAY
    scale = min(side_doors.DOOR_HEIGHT / (box[3] - box[1]), side_doors.MOST_HEIGHT / (painted_bottom - painted_top))
    building = side_doors.main_part(side_doors.resized(keyed, scale))

    left, top, right, bottom = building.getchannel('A').getbbox()
    sprite = side_doors.fold(building.crop((left, top, right, bottom)), side_doors.COLOURS)
    shift = left + sprite.width % 2
    sprite = side_doors.even(sprite)
    opening = [round(box[0] * scale) - shift, round(box[1] * scale) - top,
               round(box[2] * scale) - shift, round(box[3] * scale) - top]

    return sprite, {'width': sprite.width, 'feetY': sprite.height - 1, 'opening': opening,
                    'steps': side_doors.steps(sprite, opening[3])}


if __name__ == '__main__':
    sprite, numbers = door()
    # rimmed after the turn, so the moon's rim is on the left edge either way
    side_doors.save(moon_rimmed(sprite, 2), side_doors.OUT / 'bokor.png')
    side_doors.save(moon_rimmed(ImageOps.mirror(sprite), 2), side_doors.OUT / 'bokor-out.png')
    print('bokor', numbers)
