"""What a raft, a boat, a fish and the wind throw up on the open moat: the pictures the game had, in the colours of
the new water. Teal goes to the painted water's own green-brown by its lightness, straw to its pale gold."""
from pathlib import Path

import numpy as np
from PIL import Image

from bm_new_sheet import BEFORE, saved

ASSETS = Path('apps/web/games/steel-and-dust-2/assets')
PLACE = ASSETS / 'backdrops/beng-mealea'
# where each goes: (the start of its name, folder, the start of its new name)
HOMES = [
    ('ring-', PLACE / 'fx', 'crossing-ring-'),
    ('crossing-raft-', PLACE / 'fx', 'crossing-raft-'),
    ('crossing-gust', PLACE / 'fx', 'crossing-gust'),
    ('fish-ring', PLACE / 'dress', 'fish-ring'),
    ('crossing-buffalo-', PLACE / 'dress', 'crossing-buffalo-'),
    ('bm-dugout-', ASSETS / 'sprites/boats', 'bm-dugout-'),
    ('bm-', ASSETS / 'sprites/lake', 'bm-'),
    ('bmSplash', ASSETS / 'sprites/fx', 'bmSplash'),
]
# lightness, and the water's tone there: the finished screen's near water up to the mist on it
STEPS = [0, 60, 100, 140, 180, 255]
TONES = np.array([[24, 32, 28], [53, 69, 58], [84, 104, 88], [126, 138, 116], [172, 174, 146], [226, 214, 180]])
GOLD = np.array([0.95, 0.88, 0.84])


def in_new_water(values):
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    light = values[..., :3].astype(float) @ [0.3, 0.59, 0.11]
    # water is greener or bluer than it is red; a beast's hide and horn are neither
    wet = (green > red + 8) | (blue > red + 8)
    straw = ~wet & (red > 150) & (red > blue + 30)
    out = values.astype(float).copy()
    for i in range(3):
        out[..., i] = np.where(wet, np.interp(light, STEPS, TONES[:, i]), out[..., i])
        out[..., i] = np.where(straw, out[..., i] * GOLD[i], out[..., i])

    return out


def main():
    for path in sorted((BEFORE / 'water').glob('*.png')):
        start, folder, new = next(home for home in HOMES if path.stem.startswith(home[0]))
        values = np.asarray(Image.open(path).convert('RGBA'))
        saved(in_new_water(values), folder / f'{new}{path.stem[len(start):]}.png')


if __name__ == '__main__':
    main()
