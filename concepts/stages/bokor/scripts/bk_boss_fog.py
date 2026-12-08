"""The stand-in boss on the Roof (round-1 review, Roof colour): until the Lamplighter's own frames are
drawn he fights in the Storm Djinn's, which are saturated blue over a tan swirl. His copy of that
sheet, grid and packed, is 65 % toward grey, so the moonlit roof's tint (`enemyTint`) lays him into
its blue-teal night; the same change pixel for pixel keeps the packed sheet true to the grid.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_boss_fog.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

ENEMIES = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/sprites/enemies'
GREY_SHARE = 0.65


def greyed(image):
    # the sheets keep their colours in a palette, so only the palette moves and every pixel keeps
    # its index and its clear
    out = image.copy()
    palette = np.array(image.getpalette(), dtype=float).reshape(-1, 3)
    luma = palette @ np.array([0.299, 0.587, 0.114])
    palette += (luma[:, None] - palette) * GREY_SHARE
    out.putpalette(np.clip(np.round(palette), 0, 255).astype(np.uint8).flatten().tolist())

    return out


if __name__ == '__main__':
    for folder in (ENEMIES, ENEMIES / 'packed'):
        source = Image.open(folder / 'djinn.png')
        greyed(source).save(folder / 'djinn-fog.png', transparency=source.info['transparency'])
        print(folder / 'djinn-fog.png')
