"""Tile kit atlases made in code for the tests: each kit one stone, brighter to the right, its lip's
first rows a moss of their own, so a test can tell what was read from the kit and from where."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# far from every ramp colour, so nothing drawn in a fixed ramp colour can pass for the kit's
STONES = {'kk-road': (150, 40, 150), 'kk-moat': (120, 60, 170), 'kk-tier': (90, 140, 190), 'kk-top': (170, 90, 200)}
MOSS = (40, 200, 120)


def atlas(stone):
    brightness = np.linspace(0.5, 1.2, 128)[None, :, None]
    values = np.zeros((128, 128, 4), np.uint8)
    values[..., :3] = np.clip(np.array(stone)[None, None, :] * brightness, 0, 255)
    values[..., 3] = 255
    values[:6, :, :3] = np.clip(np.array(MOSS)[None, None, :] * brightness, 0, 255)[0]

    return Image.fromarray(values, 'RGBA')


def kit_folder(folder):
    # the four kits and the nest the top niche holds, as a game's backdrop folder has them
    folder = Path(folder)
    (folder / 'dress').mkdir(parents=True, exist_ok=True)
    for name, stone in STONES.items():
        atlas(stone).save(folder / f'kit-{name}.png')
    Image.new('RGBA', (10, 5), (110, 80, 40, 255)).save(folder / 'dress/tp-nest.png')

    return folder
