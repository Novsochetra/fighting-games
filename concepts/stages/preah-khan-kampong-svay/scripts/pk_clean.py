"""Takes the pink out of the keyed native pictures: a pixel the magenta bled into takes the colour of
the nearest clean pixels round it, or goes when it has none. No picture of this road holds pink or
purple of its own. `python3 pk_clean.py [name...]`: keyed/<name>.png -> clean/<name>.png.
"""
import sys
from collections import Counter
from colorsys import rgb_to_hsv
from pathlib import Path

from PIL import Image

WORK = Path.home() / 'ComfyUI-Shared/output/preah-khan-pixel'
ROUND = [(x, y) for y in (-1, 0, 1) for x in (-1, 0, 1) if x or y]
PASSES = 6


def is_pinkish(pixel):
    red, green, blue, alpha = pixel
    if not alpha:
        return False

    hue, saturation, value = rgb_to_hsv(red / 255, green / 255, blue / 255)
    bled = min(red, blue) - green

    return (0.76 < hue < 0.985 and saturation > 0.22 and bled > 9) and value > 0.1


def clean_round(pixels, size, spot):
    width, height = size
    x, y = spot
    found = Counter()
    for dx, dy in ROUND:
        if 0 <= x + dx < width and 0 <= y + dy < height:
            pixel = pixels[x + dx, y + dy]
            if pixel[3] and not is_pinkish(pixel):
                found[pixel] += 1 if dx and dy else 2

    return found


def clean(image):
    pixels = image.load()
    spots = [(x, y) for y in range(image.height) for x in range(image.width) if is_pinkish(pixels[x, y])]
    for _ in range(PASSES):
        left = []
        changes = {}
        for spot in spots:
            found = clean_round(pixels, image.size, spot)
            if found:
                lightness = sum(pixels[spot][:3])
                changes[spot] = min(found, key=lambda pixel: abs(sum(pixel[:3]) - lightness))
            else:
                left.append(spot)
        for spot, colour in changes.items():
            pixels[spot] = colour
        spots = left

    for spot in spots:
        pixels[spot] = (0, 0, 0, 0)

    return image


def main(names):
    (WORK / 'clean').mkdir(exist_ok=True)
    paths = [WORK / 'keyed' / f'{name}.png' for name in names] or sorted((WORK / 'keyed').glob('*.png'))
    for path in paths:
        clean(Image.open(path).convert('RGBA')).save(WORK / 'clean' / path.name)


if __name__ == '__main__':
    main(sys.argv[1:])
