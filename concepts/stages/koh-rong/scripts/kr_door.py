"""Koh Rong's end door, the lighthouse keeper's storehouse on the cove's stone quay (`kr-door-end`,
take b of four: its steps and walls end on one straight row), cut as every road's door is
(`tools/side_doors.py`) and written with its turned-round twin to assets/sprites/props/doors/.
Banteay Srei opens on the twin. Prints the numbers doors.js needs.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 kr_door.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / 'tools'))
import side_doors  # noqa: E402

PICK = 'kr-door-end-b'
# the doorway with its open leaf: Krea shaded its dark unevenly, so its box is given
DOORWAY = (358, 412, 448, 702)
# the rows under the steps' last course, where Krea drew a strip of shadow on the ground
GROUND_LINE = 899
MOON = np.array([200, 216, 232])
# the quay stands under the cove's moon: the whitewash leans silver-blue, the lantern keeps its amber
MOONLIT = np.array([159, 182, 207]) / 255
LEAN = 0.22


def lamp_glass(rgb):
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]

    return (red > 180) & (red > blue + 80) & (green > 90)


def moonlit(sprite):
    # the cove's moon is high on the right: a cool rim on each row's last painted pixel
    values = np.asarray(sprite).astype(float).copy()
    alpha = values[..., 3] > 0
    cooled = values[..., :3] * (1 - LEAN + LEAN * MOONLIT)
    keep = lamp_glass(values[..., :3])
    values[..., :3] = np.where(keep[..., None], values[..., :3], cooled)

    for y in range(values.shape[0]):
        row = np.nonzero(alpha[y])[0]
        if len(row):
            x = row[-1]
            values[y, x, :3] = values[y, x, :3] * 0.5 + MOON * 0.5

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA')


def door():
    painting = Image.open(Path.home() / f'ComfyUI-Shared/output/koh-rong/{PICK}_00001_.png').convert('RGB')
    values = np.asarray(painting).copy()
    values[GROUND_LINE:] = (255, 0, 255)

    return side_doors.door('kr', None, DOORWAY, Image.fromarray(values))


if __name__ == '__main__':
    sprite, numbers = door()
    sprite = moonlit(sprite)
    side_doors.save(sprite, side_doors.OUT / 'koh-rong.png')
    side_doors.save(ImageOps.mirror(sprite), side_doors.OUT / 'koh-rong-out.png')
    print('koh-rong', numbers)
