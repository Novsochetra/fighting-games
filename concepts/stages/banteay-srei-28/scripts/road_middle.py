"""The field bank half way out: a scarecrow and a broken fence, a long stretch of bare grass behind the farm house, then
slim palms and bamboo. The painting's two buildings are seen from a corner, so they stay out. A second bank carries on
from it: a great old tree, a stack of straw and a small house.

    road-middle.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_middle.py
"""
import numpy as np
from PIL import Image

from sd_art import MISSION, cleared, save
from sd_one_sheet import pixelized

ROAD = MISSION / 'chatgpt/road'
WIDTH, HEIGHT = 1080, 216
SCALE = 0.29
COLOURS = 14
# the row of the picture its grass stands on, on both strips
FOOT = 172
# [left, right, top, the row of its grass]: the two strips are laid end to end
FIRST = [
    (300, 470, 838, 868),
    (458, 680, 425, 458),
    (470, 985, 690, 868),
    (680, 1536, 90, 458),
]
SECOND = [(330, 560, 340, 416), (0, 1536, 56, 416)]
LEFT = 0
DEEP = 50
# so far the first bank lies over the second one's end
OVER = 8

# the air between: this share of the far side's colour lies over it
AIR = np.array([104, 142, 150])
SHARE = 0.42


def hazy(picture):
    pixels = np.asarray(picture).astype(float)
    pixels[..., :3] = pixels[..., :3] * (1 - SHARE) + AIR * SHARE

    return Image.fromarray(pixels.round().astype(np.uint8))


def joined(picture, parts):
    above = max(grass - top for _, _, top, grass in parts)
    strip = Image.new('RGBA', (sum(right - left for left, right, _, _ in parts), above + DEEP))
    x = 0
    for left, right, top, grass in parts:
        strip.paste(picture.crop((left, top, right, grass + DEEP)), (x, above - (grass - top)))
        x += right - left

    return strip, above


def sized(picture, scale):
    return hazy(picture), (round(picture.width * scale), round(picture.height * scale))


# the second bank has a row of far blue bushes, which the first one has not
def without_bushes(picture):
    pixels = np.asarray(picture).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    pixels[(blue > red + 4) & (blue > green - 6)] = 0

    return Image.fromarray(pixels)


def opened(name):
    return cleared(Image.open(ROAD / f'{name}.png'))


if __name__ == '__main__':
    first, above = joined(opened('middle'), FIRST)
    second, higher = joined(without_bushes(opened('middle-2')), SECOND)
    parts = [sized(first, SCALE), sized(second, SCALE)]
    bank, bank_on = pixelized('road-middle', parts, COLOURS)
    layer = Image.new('RGBA', (WIDTH, HEIGHT))
    layer.alpha_composite(bank_on, (LEFT + bank.width - OVER, FOOT - round(higher * SCALE)))
    layer.alpha_composite(bank, (LEFT, FOOT - round(above * SCALE)))
    save(layer, 'road-middle.png')
    print(bank.size, bank_on.size)
