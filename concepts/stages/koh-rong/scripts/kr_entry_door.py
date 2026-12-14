"""Bokor's end door turned round, pulled into the Sunset Beach's dusk for Koh Rong's way in: its
lit stone takes the low orange sun, its shade the deep dusk blue (plan.md, "Mood and light").

Reads the game's assets/sprites/props/doors/bokor-out.png and writes bokor-out-dusk.png beside it;
Bokor's own door stays as it is.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 kr_entry_door.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

DOORS = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/sprites/props/doors'
SUN = np.array([255, 196, 140]) / 255
SHADE = np.array([52, 62, 98])
SHADE_SHARE = 0.35
# below this the stone is in shadow, which takes the dusk's blue instead of the sun's orange
SHADOW_LUMA = 85
LUMA = np.array([0.299, 0.587, 0.114])


def at_dusk(rgb):
    lit = rgb * SUN
    shadow = (rgb @ LUMA) < SHADOW_LUMA
    lit[shadow] = rgb[shadow] + (SHADE - rgb[shadow]) * SHADE_SHARE

    return lit


def main():
    door = np.array(Image.open(DOORS / 'bokor-out.png').convert('RGBA')).astype(np.float64)
    door[..., :3] = at_dusk(door[..., :3])
    pixels = np.clip(np.round(door), 0, 255).astype(np.uint8)
    Image.fromarray(pixels, 'RGBA').save(DOORS / 'bokor-out-dusk.png', optimize=True)


if __name__ == '__main__':
    main()
