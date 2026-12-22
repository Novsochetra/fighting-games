"""What a lamp of the Dig stands on.

dress/dig-lamp-foot     two loose bricks and a half one, with the raiders' oil lamp on them

Run: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_lamps.py
"""
import numpy as np

from sp_zone_dig_draw import SHADE, save

BRICK = [(46, 32, 32), (96, 58, 42), (142, 86, 54), (188, 124, 76)]


def brick(values, at, wide):
    """One brick on its bed: lit along its top and its left end, cool to the right and under it."""
    top, left = at
    values[top:top + 4, left:left + wide] = (*BRICK[1], 255)
    values[top, left:left + wide - 1, :3] = BRICK[3]
    values[top + 1, left:left + wide * 2 // 3, :3] = BRICK[2]
    values[top:top + 3, left, :3] = BRICK[3]
    values[top + 3, left:left + wide, :3] = BRICK[0]
    values[top + 1:top + 4, left + wide - 1, :3] = SHADE


def lamp_foot():
    values = np.zeros((9, 26, 4))
    brick(values, (0, 7), 13)
    brick(values, (4, 3), 11)
    brick(values, (4, 14), 10)
    values[8, 2:25] = (*SHADE, 255)

    return values


if __name__ == '__main__':
    save(lamp_foot(), 'dress/dig-lamp-foot')
