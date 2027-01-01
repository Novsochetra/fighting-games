"""The road's near plants, dark and low in the corners, laid on one long strip that passes before the hero.

    road-front.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_front.py
"""
from PIL import Image

from sd_art import CACHE, put, save

WIDTH, HEIGHT = 1900, 216
# each plant's left edge on the strip, and the row its lowest leaf ends on: so low that it never covers the path
PLANTS = [('taro', 180, 250), ('fern', 706, 272), ('cane', 1300, 292)]

if __name__ == '__main__':
    strip = Image.new('RGBA', (WIDTH, HEIGHT + 60))
    for name, x, foot in PLANTS:
        put(strip, Image.open(CACHE / f'done-{name}.png').convert('RGBA'), x, foot)

    save(strip.crop((0, 0, WIDTH, HEIGHT)), 'road-front.png')
