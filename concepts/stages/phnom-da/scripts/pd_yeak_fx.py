"""The Yeak's effect strips, in the flood's own ochre: `~/flux3-env/bin/python pd_yeak_fx.py`. Writes
assets/sprites/fx/<name>.png and prints their lines for src/data/fx-sprites.js. One pixel here is one
game pixel, so the game draws them at scale 2."""
import os
from pathlib import Path

import numpy as np
from PIL import Image

from pd_art import GAME, sheet
from pd_yeak_block import drift, flight, standing
from pd_yeak_flood import boil, spout
from pd_yeak_light import slam, sweep
from pd_yeak_water import splash

# name: [cell, the pixel that sits on the effect's point, ticks a frame, frames]
STRIPS = {
    'floodSplash': [(112, 60), (56, 58), 4, splash((112, 60), (56, 58))],
    'floodSpout': [(64, 78), (32, 76), 4, spout((64, 78), (32, 76))],
    'floodBoil': [(44, 18), (22, 16), 5, boil((44, 18), (22, 16))],
    'yeakSweep': [(244, 56), (106, 26), 3, sweep((244, 56), (106, 26))],
    'yeakSlam': [(136, 110), (24, 96), 3, slam((136, 110), (24, 96))],
    'laterite': [(48, 48), (24, 46), 6, flight() + standing()],
    'floodDrift': [(76, 40), (38, 36), 1, drift((76, 40), (38, 36))],
}


def strip(cell, frames):
    out = Image.new('RGBA', (cell[0] * len(frames), cell[1]))
    for i, frame in enumerate(frames):
        out.paste(Image.fromarray(np.asarray(frame)), (i * cell[0], 0))

    return out


def indexed(picture):
    """One byte a pixel, whatever few colours it has: a palette of under 17 would be packed tighter,
    which the tests' own reader does not read."""
    pixels = np.asarray(picture)
    solid = pixels[..., 3] > 0
    colours, index = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    flat = np.zeros(solid.shape, np.uint8)
    flat[solid] = index.reshape(-1) + 1
    out = Image.fromarray(flat, 'P')
    out.putpalette([0, 0, 0, *colours.reshape(-1).tolist()] + [0] * (765 - colours.size))

    return out, len(colours)


def main():
    for name, (cell, point, ticks, frames) in STRIPS.items():
        out, colours = indexed(strip(cell, frames))
        out.save(GAME / f'sprites/fx/{name}.png', transparency=0)
        size = f'frameWidth: {cell[0]}, frameHeight: {cell[1]}, frames: {len(frames)}, ticks: {ticks}'
        print(f'  {name}: {{ {size}, anchorX: {point[0]}, anchorY: {point[1]} }}, // {colours} colours')
        if look := os.environ.get('PD_LOOK'):
            sheet([Image.fromarray(np.asarray(frame)) for frame in frames], Path(look) / f'fx-{name}.png', 4, 5)


if __name__ == '__main__':
    main()
