"""The lions' roar: the pack's howl rings turned to amber light, the lions' own colour.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_lion_howl.py
"""
from pathlib import Path

from PIL import Image

FX = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/sprites/fx'
RAMP = [(70, 30, 18), (134, 62, 24), (206, 112, 34), (246, 170, 62), (255, 214, 130), (255, 246, 214)]


def warm(pixel, low, high):
    red, green, blue, alpha = pixel
    if not alpha:
        return (0, 0, 0, 0)

    light = (0.3 * red + 0.59 * green + 0.11 * blue - low) / (high - low)
    step = min(len(RAMP) - 1, int(light * len(RAMP)))

    return (*RAMP[step], alpha)


def main():
    rings = Image.open(FX / 'howl.png').convert('RGBA')
    pixels = list(rings.getdata())
    lights = [0.3 * r + 0.59 * g + 0.11 * b for r, g, b, a in pixels if a]
    rings.putdata([warm(pixel, min(lights), max(lights) + 1) for pixel in pixels])
    rings.save(FX / 'lionHowl.png', optimize=True)


if __name__ == '__main__':
    main()
