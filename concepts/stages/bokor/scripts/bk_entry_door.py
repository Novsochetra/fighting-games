"""Koh Ker's end door turned round, pulled into the Cliff Road's silver light for Bokor's way in.

Reads the game's assets/sprites/props/doors/koh-ker-out.png and writes koh-ker-out-mist.png beside
it; Koh Ker's own door stays as it is.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_entry_door.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

DOORS = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/sprites/props/doors'
GREYING = 0.25
SILVER = np.array([223, 232, 230]) / 255
SHADE = np.array([47, 76, 85])
SHADE_SHARE = 0.3
# below this the stone is in shadow, which takes the road's teal shade instead of red-brown
SHADOW_LUMA = 90
LUMA = np.array([0.299, 0.587, 0.114])


def misted(rgb):
    grey = (rgb @ LUMA)[..., None]
    rgb = rgb + (grey - rgb) * GREYING
    rgb = rgb * SILVER
    shadow = (rgb @ LUMA) < SHADOW_LUMA
    rgb[shadow] = rgb[shadow] + (SHADE - rgb[shadow]) * SHADE_SHARE

    return rgb


def main():
    door = np.array(Image.open(DOORS / 'koh-ker-out.png').convert('RGBA')).astype(np.float64)
    door[..., :3] = misted(door[..., :3])
    pixels = np.clip(np.round(door), 0, 255).astype(np.uint8)
    Image.fromarray(pixels, 'RGBA').save(DOORS / 'koh-ker-out-mist.png', optimize=True)


if __name__ == '__main__':
    main()
