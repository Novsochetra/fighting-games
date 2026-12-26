"""Writes the frames of an effect side by side as one strip (assets/sprites/fx)."""
from PIL import Image

from pk_fx_lib import GAME

SPRITES = GAME / 'assets/sprites/fx'


def strip(name, frames):
    size = frames[0].size
    whole = Image.new('RGBA', (size[0] * len(frames), size[1]))
    for i, frame in enumerate(frames):
        whole.paste(frame, (i * size[0], 0))

    whole.save(SPRITES / f'{name}.png', optimize=True)
    print(name, f'{len(frames)} frames of {size[0]} x {size[1]}')
